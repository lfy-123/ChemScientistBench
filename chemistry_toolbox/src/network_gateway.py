"""Run-scoped model and MCP gateways for sandboxed agents."""
from datetime import datetime, timezone
import hashlib
import http.client
from http.server import BaseHTTPRequestHandler
import json
from pathlib import Path
import re
import selectors
import shutil
import socket
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from urllib.parse import urlsplit, unquote

DATA_HOSTS = {
    'pubchem': {'pubchem.ncbi.nlm.nih.gov'},
}
MODEL_RESPONSE_TIMEOUT_SECONDS = 600
MODEL_STREAM_IDLE_TIMEOUT_SECONDS = 300
MODEL_CLIENT_TIMEOUT_SECONDS = MODEL_RESPONSE_TIMEOUT_SECONDS + 60


class SSECommentFilter:
    """Drop SSE comments across arbitrary chunks; preserve all data bytes."""
    def __init__(self):
        self.line_start, self.comment, self.removed = True, False, 0

    def feed(self, chunk):
        output = bytearray()
        for part in re.split(b'([\r\n])', chunk):
            if not part:
                continue
            if part in (b'\r', b'\n'):
                output.extend(part)
                self.line_start = True
                continue
            if self.line_start:
                self.comment = part.startswith(b':')
                self.removed += self.comment
            self.line_start = False
            if not self.comment:
                output.extend(part)
        return bytes(output)


class ResponseProgress:
    """Recognize inference progress without retaining response content."""
    def __init__(self, streaming):
        self.streaming, self.buffer, self.useful = streaming, b'', False
        self.response_id, self.completed = None, False
        self.message_content, self.error = False, None
        self.usage = {}

    def feed(self, chunk):
        self.useful = False
        if not self.streaming:
            self.buffer += chunk
            try:
                event = json.loads(self.buffer)
            except ValueError:
                return False  # Partial JSON is not confirmed inference.
            if not isinstance(event, dict):
                return False
            self.response_id = event.get('id')
            self.observe(event)
            self.useful = not self.error
            return self.useful
        self.buffer += chunk
        lines = self.buffer.split(b'\n')
        self.buffer = lines.pop()
        progress = False
        for line in lines:
            if not line.startswith(b'data:'):
                continue
            data = line[5:].strip()
            if data == b'[DONE]':
                continue
            try:
                event = json.loads(data)
            except ValueError:
                continue
            if not isinstance(event, dict):
                continue
            self.observe(event)
            kind = event.get('type', '')
            advanced = bool(event.get('delta')) or kind in {
                'response.output_item.done', 'response.completed', 'response.failed',
                'response.incomplete', 'message_stop', 'error',
            } or any(c.get('delta') or c.get('finish_reason') for c in event.get('choices', [])) or any(
                c.get('content', {}).get('parts') or c.get('finishReason') for c in event.get('candidates', []))
            progress |= advanced
            self.useful |= advanced and not self.error
        return progress

    def observe(self, event):
        kind = event.get('type')
        for obj in (event, event.get('response'), event.get('message')):
            if isinstance(obj, dict):
                counts = obj.get('usage') or obj.get('usageMetadata')
                if isinstance(counts, dict):
                    self.usage.update(counts)
        if kind in {'error', 'response.failed'} or event.get('error'):
            self.error = event.get('error') or event.get('response', {}).get('error') or {'message': 'Model response failed'}
        if any(c.get('finish_reason') for c in event.get('choices', [])):
            self.completed = True
        if kind == 'message_start':
            self.response_id = event.get('message', {}).get('id')
            self.message_content |= bool(event.get('message', {}).get('content'))
        if kind in {'content_block_start', 'content_block_delta'}:
            self.message_content = True
        if kind in {'response.completed', 'response.incomplete'}:
            self.response_id = event.get('response', {}).get('id')
            self.completed = True
        elif kind == 'message_stop':
            self.completed = True
            if not self.message_content:
                self.error = {'code': 'empty_model_response', 'status_code': 502,
                              'message': 'Model stream ended without any content blocks.'}
        elif any(c.get('finishReason') for c in event.get('candidates', [])):
            self.response_id = event.get('responseId')
            self.completed = True


def relay(left, right):
    with selectors.DefaultSelector() as selector:
        for stream in (left, right):
            selector.register(stream, selectors.EVENT_READ)
        while True:
            for key, _ in selector.select():
                source = key.fileobj
                try:
                    data = source.recv(65536)
                    if not data:
                        return
                    (right if source is left else left).sendall(data)
                except ConnectionError:
                    return  # A controlled CLI stop closes its tunnel peers.


def external_retrieval(value):
    if isinstance(value, dict):
        if isinstance(value.get('type'), str) and (value['type'] in {'web_search', 'web_search_preview', 'mcp'}
                or value['type'].startswith(('web_search_', 'web_fetch_'))):
            return True
        if set(value) & {'googleSearch', 'google_search', 'googleSearchRetrieval', 'urlContext', 'url_context', 'web_search_options'} or value.get('enable_search') is True:
            return True
        for key in ('image_url', 'file_url', 'fileUri', 'file_uri', *(['url'] if value.get('type') == 'url' else [])):
            url = value.get(key)
            if isinstance(url, dict): url = url.get('url')
            if isinstance(url, str) and url.lower().startswith(('http://', 'https://')):
                return True
        return any(external_retrieval(v) for v in value.values())
    return isinstance(value, list) and any(external_retrieval(v) for v in value)


def restore_function_namespaces(request):
    """Fill only missing, uniquely declared function namespaces in outgoing history."""
    if not isinstance(request, dict) or not isinstance(request.get('input'), list):
        return []
    declarations, repairs = {}, []

    def register(tools, namespace=None):
        for tool in tools or []:
            if not isinstance(tool, dict):
                continue
            if tool.get('type') == 'namespace':
                register(tool.get('tools'), tool['name'])
            elif tool.get('type') == 'function' and tool.get('name'):
                declarations.setdefault(tool['name'], set()).add(namespace)

    register(request.get('tools'))
    for index, item in enumerate(request['input']):
        if not isinstance(item, dict):
            continue
        if item.get('type') in {'additional_tools', 'tool_search_output'}:
            register(item.get('tools'))
        elif item.get('type') == 'function_call' and 'namespace' not in item:
            candidates = declarations.get(item.get('name'), set())
            if len(candidates) == 1 and None not in candidates:
                item['namespace'] = next(iter(candidates))
                repairs.append({'index': index, 'call_id': item.get('call_id'),
                                'name': item['name'], 'namespace': item['namespace']})
    return repairs


class UnixServer(socketserver.ThreadingMixIn, socketserver.UnixStreamServer):
    daemon_threads = True


class Gateway:
    def __init__(self, *, internet=False, research_store=None):
        self.directory = Path(tempfile.mkdtemp(prefix='csb-network-', dir='/tmp'))
        self.servers, self.channels = [], []
        self.internet = internet
        self.research_store = research_store
        if research_store is not None:
            from chemistry_toolbox.src.research_time import ledger
            ledger(research_store)
        self.model_event = None
        self._model_lock = threading.Lock()
        self._successful_request = self._recovered_at = 0
        self._requests = {}
        self.pending_responses = set()
        self.completed_responses = set()
        self._request_activity = 0
        self._control_stop = threading.Event()

    def activity(self):
        with self._model_lock:
            return {'last_activity_at': self._request_activity, 'requests': [
                {k: v for k, v in row.items() if k not in {'connection', 'socket'}} for row in self._requests.values()]}

    def model_status(self, request_started, *, error=None, started_at=None):
        with self._model_lock:
            if error and request_started < self._successful_request:
                return  # A newer request has already delivered a successful response.
            now = time.time()
            if error:
                self.model_event = {'at': now, 'error': error, 'recovered_at': self._recovered_at,
                                    'started_at': max(started_at, self._recovered_at)}
            else:
                self._successful_request = max(self._successful_request, request_started)
                self._recovered_at = now
                self.model_event = {'at': now, 'recovered': True}

    def add(self, handler):
        if self.internet:
            server = socketserver.ThreadingTCPServer(('127.0.0.1', 0), handler)
            server.daemon_threads = True
            port = server.server_address[1]
        else:
            port = 18080 + len(self.channels)
            path = self.directory / f'{port}.sock'
            server = UnixServer(str(path), handler)
            path.chmod(0o600)
            self.channels.append({'port': port, 'socket': str(path)})
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.servers.append(server)
        return f'http://127.0.0.1:{port}'

    def tcp(self, address):
        class Tunnel(socketserver.BaseRequestHandler):
            def handle(self):
                with socket.create_connection(address, timeout=30) as upstream:
                    upstream.settimeout(None)
                    relay(self.request, upstream)
        return self.add(Tunnel)

    def model(self, base_url, *, codex_request_log=None, event_log=None, request_allowed=None, request_transform=None,
              external_budget=None):
        from httpx import DecodingError
        from httpx._decoders import SUPPORTED_DECODERS, MultiDecoder
        base = urlsplit(base_url)
        if base.scheme not in {'http', 'https'} or not base.hostname or base.username or base.query or base.fragment:
            raise ValueError('Model gateway requires a fixed HTTP(S) base URL')
        prefix = base.path.rstrip('/')
        log = Path(event_log) if event_log else self.directory / 'requests.jsonl'
        allow_internet = self.internet
        gateway = self

        class Model(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def log_request(self, code='-', size='-'):
                pass

            def record(self, stage, **details):
                with log.open('a') as stream:
                    stream.write(json.dumps({'at': time.time(), 'request_id': self.request_id,
                        'stage': stage, **details}) + '\n')

            def do_POST(self):
                self.request_id = uuid.uuid4().hex
                self.reserved = False
                try:
                    self.forward()
                finally:
                    if self.reserved:
                        external_budget.finish(self.request_id, self.meter)
                    if request_allowed is not None:
                        with gateway._model_lock:
                            gateway.pending_responses.discard(self.request_id)

            do_GET = do_POST

            def forward(self):
                path = urlsplit(self.path)
                started = last_data = time.time()
                self.record('received', method=self.command, path=path.path)
                relative = path.path[len(prefix):] if path.path.startswith(prefix + '/') else ''
                allowed = r'/(?:v1(?:beta)?/)?(?:responses(?:/compact)?|messages(?:/count_tokens)?|chat/completions|models(?:/[^/]+)?)'
                if path.scheme or path.netloc or unquote(path.path) != path.path or not re.fullmatch(allowed, relative):
                    self.send_error(403, 'Only configured model inference endpoints are available'); return
                if self.headers.get('Transfer-Encoding'):
                    self.send_error(400, 'Send a Content-Length for model requests'); return
                body = self.rfile.read(int(self.headers.get('Content-Length', 0)))
                try:
                    payload = json.loads(body) if body else None
                    if not allow_internet and external_retrieval(payload):
                        self.send_error(403, 'Server-side web search and URL retrieval are disabled'); return
                except ValueError:
                    self.send_error(400, 'Model request must be JSON'); return
                if external_budget and self.command == 'POST' and not relative.endswith(('/count_tokens', ':countTokens')):
                    status = external_budget.reserve(relative, payload)
                    if status:
                        self.record('external_budget_rejected', status=status)
                        self.send_error(status, 'External model request rejected by run policy'); return
                    self.reserved = True
                    self.meter = None
                    body = json.dumps(payload).encode()
                if request_transform is not None:
                    transformed = request_transform(relative, payload)
                    if isinstance(transformed, tuple):
                        status, reply = transformed
                        if status == 409:
                            # Stop the CLI at a request boundary without saving
                            # a synthetic API error into its persistent history.
                            self.record('controller_handoff')
                            gateway._control_stop.wait()
                            self.close_connection = True
                            return
                        streaming = status == 200 and relative.endswith(':streamGenerateContent')
                        raw = (('data: ' + json.dumps(reply) + '\n\n') if streaming else json.dumps(reply)).encode()
                        self.record('local_response', status=status)
                        if status >= 400 and status != 409:
                            gateway.model_status(started, started_at=started, error={'status_code': status,
                                'message': (reply.get('error') or {}).get('message', 'Request rejected')})
                        self.send_response(status)
                        self.send_header('Content-Type', 'text/event-stream' if streaming else 'application/json')
                        self.send_header('Content-Length', str(len(raw)))
                        self.end_headers(); self.wfile.write(raw)
                        return
                    payload = transformed
                    body = json.dumps(payload).encode() if payload is not None else b''
                if (request_allowed is not None and self.command == 'POST'
                        and not relative.endswith(('/count_tokens', ':countTokens'))):
                    with gateway._model_lock:
                        decision = request_allowed()
                        if decision is True:
                            gateway.pending_responses.add(self.request_id)
                    if decision == 'pending':
                        self.record('response_budget_pending')
                        self.send_error(429, 'Remaining model responses are in flight'); return
                    if decision == 'timing_unavailable':
                        self.record('timing_unavailable')
                        self.send_error(503, 'Research time accounting is temporarily unavailable'); return
                    if decision == 'reporting':
                        gateway.reporting_requested = True
                        self.record('reporting_required')
                        if request_transform is not None:
                            gateway._control_stop.wait()
                            self.close_connection = True
                            return
                        self.send_error(409, 'Resume the original session with the reporting instruction'); return
                    if not decision:
                        gateway.response_limit_reached = True
                        self.record('response_limit')
                        if request_transform is not None:
                            gateway._control_stop.wait()
                            self.close_connection = True
                            return
                        self.send_error(429, 'Model response budget exhausted'); return
                if codex_request_log is not None and relative in {'/responses', '/responses/compact'}:
                    repairs = restore_function_namespaces(payload)
                    if repairs:
                        original = body
                        body = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).encode()
                        with codex_request_log.open('a') as stream:
                            stream.write(json.dumps({'at': datetime.now(timezone.utc).isoformat(), 'path': path.path,
                                'repairs': repairs, 'original_sha256': hashlib.sha256(original).hexdigest(),
                                'forwarded_sha256': hashlib.sha256(body).hexdigest()}) + '\n')
                connection = http.client.HTTPSConnection if base.scheme == 'https' else http.client.HTTPConnection
                headers = {k: v for k, v in self.headers.items() if k.lower() not in
                           {'host', 'content-length', 'connection', 'proxy-authorization', 'proxy-connection', 'transfer-encoding', 'upgrade'}}
                gemini_stream = relative.endswith(':streamGenerateContent')
                if gemini_stream:
                    headers = {k: v for k, v in headers.items() if k.lower() != 'accept-encoding'}
                    headers['Accept-Encoding'] = 'identity'
                upstream = connection(base.hostname, base.port, timeout=30)
                responded, first_data, sending, successful = False, True, False, False
                inference = self.command == 'POST' and not relative.endswith(('/count_tokens', ':countTokens'))
                clock = None
                if inference and gateway.research_store is not None:
                    from chemistry_toolbox.src.research_time import Activity
                    clock = Activity(gateway.research_store, 'request:' + self.request_id, 'inference')
                if inference:
                    with gateway._model_lock:
                        gateway._requests[self.request_id] = {'request_id': self.request_id,
                            'started_at': started, 'last_progress_at': started, 'connection': upstream}
                        gateway._request_activity = started
                try:
                    upstream.connect()
                    model_socket = upstream.sock
                    if inference:
                        with gateway._model_lock:
                            gateway._requests[self.request_id]['socket'] = model_socket
                    model_socket.settimeout(MODEL_RESPONSE_TIMEOUT_SECONDS)
                    upstream.request(self.command, self.path, body=body, headers=headers)
                    self.record('sent', request_bytes=len(body))
                    response = upstream.getresponse()
                    encodings = response.getheader('Content-Encoding', 'identity').lower().split(',')
                    if any(name.strip() not in SUPPORTED_DECODERS for name in encodings):
                        raise http.client.HTTPException('Model response encoding cannot be observed')
                    decoder = MultiDecoder([SUPPORTED_DECODERS[name.strip()]() for name in encodings])
                    progress = ResponseProgress('text/event-stream' in response.getheader('Content-Type', ''))
                    if self.reserved and 200 <= response.status < 300:
                        self.meter = progress
                    # Strip heartbeat comments from Gemini streams without altering model data.
                    comments = SSECommentFilter() if (gemini_stream and progress.streaming
                        and response.getheader('Content-Encoding', 'identity').lower() == 'identity') else None
                    last_progress = time.time()
                    self.record('headers', status=response.status,
                        upstream_request_id=response.getheader('x-request-id'), elapsed_seconds=time.time() - started)
                    if inference and response.status >= 400:
                        gateway.model_status(started, started_at=started,
                            error={'status_code': response.status, 'message': response.reason})
                    # HTTPConnection can detach its socket for Connection: close.
                    model_socket.settimeout(MODEL_STREAM_IDLE_TIMEOUT_SECONDS)
                    self.connection.settimeout(MODEL_STREAM_IDLE_TIMEOUT_SECONDS)
                    sending = True
                    self.send_response(response.status)
                    for key, value in response.getheaders():
                        if comments and key.lower() == 'content-length':
                            continue
                        if key.lower() not in {'connection', 'transfer-encoding', 'keep-alive'}:
                            self.send_header(key, value)
                    self.send_header('Connection', 'close'); self.end_headers()
                    responded = True
                    sending = False
                    while chunk := response.read1(65536):
                        last_data = time.time()
                        if comments:
                            chunk = comments.feed(chunk)
                        advanced = progress.feed(decoder.decode(chunk))
                        if inference and progress.error and response.status < 400:
                            gateway.model_status(started, started_at=started, error=progress.error)
                        if (inference and not progress.error and 200 <= response.status < 300 and
                                (progress.completed or (request_allowed is not None and not progress.streaming and advanced))):
                            with gateway._model_lock:
                                gateway.pending_responses.discard(self.request_id)
                                gateway.completed_responses.add(progress.response_id or self.request_id)
                        if advanced:
                            last_progress = last_data
                            if inference:
                                with gateway._model_lock:
                                    gateway._requests[self.request_id]['last_progress_at'] = last_progress
                                    gateway._request_activity = last_progress
                        elif last_data - last_progress >= MODEL_RESPONSE_TIMEOUT_SECONDS:
                            raise TimeoutError('model stream contains no inference progress')
                        if clock and progress.useful and response.status < 400:
                            if progress.completed and not progress.error:
                                clock.finish()
                            else:
                                clock.confirm()
                        if chunk:
                            sending = True
                            self.wfile.write(chunk); self.wfile.flush()
                            sending = False
                            if first_data:
                                self.record('first_data', elapsed_seconds=last_data - started)
                                first_data = False
                        if advanced and not progress.error and inference and response.status < 400 and not successful:
                            gateway.model_status(started)
                            successful = True
                    if comments:
                        if comments.removed:
                            self.record('sse_comments_removed', count=comments.removed)
                        if response.status < 400 and not progress.completed:
                            raise http.client.IncompleteRead(b'')
                    if clock and successful and not progress.error and not progress.streaming:
                        clock.finish()
                    self.record('finished', status=response.status, last_data_at=last_data,
                                elapsed_seconds=time.time() - started)
                except (OSError, http.client.HTTPException, DecodingError) as exc:
                    message = f'Model transport {type(exc).__name__}: {exc}'
                    self.record('client_disconnected' if sending else 'error', error=message, last_data_at=last_data,
                                elapsed_seconds=time.time() - started)
                    if inference and not sending:
                        gateway.model_status(started, started_at=last_data,
                            error={'status_code': 504 if isinstance(exc, TimeoutError) else 502, 'message': message})
                    if not responded:
                        try:
                            self.send_error(504 if isinstance(exc, TimeoutError) else 502, 'Model upstream unavailable')
                        except OSError:
                            pass  # The CLI may already have abandoned this request.
                    self.close_connection = True
                finally:
                    upstream.close()
                    if inference:
                        with gateway._model_lock:
                            gateway._requests.pop(self.request_id, None)
                            gateway._request_activity = time.time()
        return self.add(Model) + prefix

    def data_proxy(self, hosts):
        class Proxy(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_CONNECT(self):
                host, separator, port = self.path.rpartition(':')
                if not separator or host not in hosts or port != '443':
                    self.send_error(403, 'Destination is not an approved scientific data service'); return
                try:
                    with socket.create_connection((host, 443), timeout=30) as upstream:
                        upstream.settimeout(None)
                        self.send_response(200); self.end_headers()
                        relay(self.connection, upstream)
                except OSError:
                    self.close_connection = True
        return self.add(Proxy)

    def wrap(self, argv):
        config = self.directory / 'channels.json'
        config.write_text(json.dumps(self.channels)); config.chmod(0o600)
        mounts = [(config, False), *((Path(c['socket']), False) for c in self.channels)]
        return [sys.executable, '-S', __file__, str(config), *map(str, argv)], mounts

    def close(self):
        self._control_stop.set()
        with self._model_lock:
            requests = list(self._requests.values())
        for row in requests:
            if row.get('socket'):
                try: row['socket'].shutdown(socket.SHUT_RDWR)
                except OSError: pass
            row['connection'].close()
        for server in self.servers:
            server.shutdown(); server.server_close()
        self.servers.clear()
        if self.research_store is not None:
            from chemistry_toolbox.src.research_time import flush, TimingUnavailable
            try:
                flush(self.research_store)
            except TimingUnavailable as exc:
                print(f'research_time_unsaved: {exc}', file=sys.stderr, flush=True)
        shutil.rmtree(self.directory, ignore_errors=True)


def guest(config, argv):
    servers = []
    for channel in json.loads(Path(config).read_text()):
        def forward(request, address, server, path=channel['socket']):
            with request, socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as upstream:
                upstream.connect(path)
                relay(request, upstream)
        server = socketserver.ThreadingTCPServer(('127.0.0.1', channel['port']), forward)
        server.daemon_threads = True
        threading.Thread(target=server.serve_forever, daemon=True).start()
        servers.append(server)
    return subprocess.call(argv)


if __name__ == '__main__':
    sys.exit(guest(sys.argv[1], sys.argv[2:]))
