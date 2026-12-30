"""Create a judge-only view. Run metadata and original scientific files stay private."""
import gzip
import io
import json
import os
from pathlib import Path
import re
import shutil
import tarfile
import tempfile
import zipfile

from evaluation.provenance.evidence_archive import PROVIDER_DIRS
from evaluation.settings import PROJECT_ROOT

MATERIALS = PROJECT_ROOT / ".cache/runtime/.judge-materials"

PRIVATE = {'_meta.json', '_score.json', '_score_history.jsonl', '_scoring_attempt.json',
           '_agent_output.jsonl', '_model_io.jsonl', '_agent_events.jsonl',
           '_tool_call_events.jsonl', '_tool_trace.jsonl', '_toolbox_catalog.json', 'INSTRUCTIONS.md'}
IDENTITY = {'configured_agent_model', 'configured_judge_model', 'agent_model', 'agent_name',
            'agent_key', 'agent_kind', 'agent_command', 'provider_session_id', 'run_id'}


def public_file(ref):
    path = Path(ref)
    return (path.name not in PRIVATE and PROVIDER_DIRS.isdisjoint(path.parts) and not ref.startswith((
        'control/execution.sqlite3', 'control/research_time/', 'control/antigravity_home/', 'workspace/_agent_protocol/',
        'workspace/.runtime/', 'workspace/scores/', 'workspace/logs/', 'workspace/config.json', 'workspace/results.json',
    )))


def area(directory):
    """Keep the physical cwd, HOME and real paths independent of caller-chosen names."""
    MATERIALS.mkdir(parents=True, exist_ok=True, mode=0o700)
    view = Path(tempfile.mkdtemp(dir=MATERIALS))
    (view / "owner").write_text(str(Path(directory).resolve()))
    return view


def finish_view(directory):
    """Keep the judge transcript and checkpoint, discard its temporary evidence copy."""
    link = directory / "evidence"
    view = link.resolve().parent
    if not link.is_symlink() or view.parent != MATERIALS.resolve() or (view / "owner").read_text() != str(directory):
        return
    initial = directory / "initial"
    if not initial.is_symlink() or initial.resolve() != view / "initial":
        return
    initial.unlink()
    shutil.move(view / "initial", initial)
    shutil.rmtree(directory / "initial/evidence")
    link.unlink()
    shutil.rmtree(view)


def private_view(directory):
    directory = Path(directory).resolve()
    evidence = directory / 'evidence'
    if evidence.is_symlink() and evidence.resolve().parent.parent.name == '.judge-materials':
        view = evidence.resolve().parent
    else:
        view = area(directory)
    for name in ('evidence', 'initial'):
        old = directory / name
        target = view / name
        if old.is_symlink() and old.resolve() == target:
            continue
        if old.exists():
            old.rename(target)
        else:
            target.mkdir()
        old.symlink_to(target, target_is_directory=True)
    return view


def check_view(view, files, blind):
    """Do not follow an old repeat's links into a non-anonymous score tree."""
    evidence = view / 'evidence'
    private = ('workspace/_meta.json', 'workspace/_agent_protocol', 'control/research_time',
               'control/antigravity_home')
    if any((evidence / name).exists() for name in private):
        raise ValueError('Unblinded grading material: prepare fresh evidence')
    for item in files:
        blind.check_ref(item['ref'])
        if not public_file(item['ref']):
            raise ValueError('Private file in grading index')
    for path in [evidence, *evidence.iterdir()]:
        target = path.resolve(strict=True)
        if '.judge-materials' not in target.parts or blind.pattern.search(str(target)):
            raise ValueError('Non-anonymous evidence location')


class Blind:
    def __init__(self, workspace, meta):
        self.workspace = str(Path(workspace).resolve())
        model = meta.get('configured_agent_model') or meta.get('agent_model') or meta.get('model') or ''
        models = {model}
        if meta.get('agent_kind') == 'external':
            models.update(m.strip() for m in (meta.get('model') or '').split(','))
        names = {name for m in models for name in (m, m.split('/')[-1], m.removesuffix('-official'), m.removesuffix('-tiered'))}
        names |= {n.removeprefix('claude-') for n in names}
        # Reports can use a display name (Claude Opus 5.5) instead of the API ID.
        names |= {re.sub(r'(?<=\d)-(?=\d)', '.', n).replace('-', ' ') for n in names}
        names |= {re.sub('[^a-zA-Z0-9]+', '_', n) for n in names}
        if meta.get('run_id'):
            names.add(meta['run_id'])
        if model.lower() == 'gpt-6.1-sol':
            names.add('codex_gpt61_high')
        # Do not treat a CLI name or a scientific model field as the language model.
        self.names = sorted({n for n in names if n}, key=len, reverse=True)
        # Match whole identifiers. Short IDs like o3 must not erase O3 or HSO3.
        labels = [f"(?-i:{n})" if re.fullmatch(r'[a-z]\d+', n) else re.escape(n) for n in self.names]
        pattern = r'(?<![a-z0-9])(?:' + '|'.join(labels) + r')(?![a-z0-9])' if labels else r'(?!)'
        self.pattern = re.compile(pattern, re.I)
        self.byte_pattern = re.compile(pattern.encode(), re.I)
        self.private = [self.workspace.lower().encode(), b'configured_agent_model', b'"agent_model"']
        self.needles = [n.lower().encode() for n in self.names] + self.private

    def text(self, v):
        v = v.replace(self.workspace + '/', '').replace(self.workspace, '.')
        return self.pattern.sub('', v)

    def clean(self, value):
        if isinstance(value, dict):
            return {self.text(k): self.clean(v) for k, v in value.items()
                    if k not in IDENTITY and not (isinstance(v, str) and self.pattern.fullmatch(v.strip()))}
        if isinstance(value, list):
            return [self.clean(v) for v in value]
        return self.text(value) if isinstance(value, str) else value

    def check_ref(self, ref):
        if Path(ref).is_absolute() or '..' in Path(ref).parts or self.pattern.search(ref):
            raise ValueError('Unsafe or identifying evidence filename')

    def contains(self, data):
        lower = data.lower()
        return any(n in lower for n in self.private) or bool(self.byte_pattern.search(data))

    def filtered(self, data, name):
        if data.startswith(b'\x1f\x8b') and name.endswith(('.gz', '.tgz')):
            raw = gzip.decompress(data)
            result = self.filtered(raw, name.rsplit('.', 1)[0])
            return data if result == raw else gzip.compress(result, mtime=0)
        if data.startswith(b'PK\x03\x04') and zipfile.is_zipfile(io.BytesIO(data)):
            target = io.BytesIO()
            changed = False
            with zipfile.ZipFile(io.BytesIO(data)) as src, zipfile.ZipFile(target,'w') as dst:
                for entry in src.infolist():
                    self.check_ref(entry.filename)
                    raw = src.read(entry)
                    result = self.filtered(raw, entry.filename)
                    changed |= raw != result
                    dst.writestr(entry, result)
            return target.getvalue() if changed else data
        if not self.contains(data):
            return data
        if data[257:262] == b'ustar':
            target = io.BytesIO()
            with tarfile.open(fileobj=io.BytesIO(data)) as src, tarfile.open(fileobj=target,mode='w') as dst:
                for member in src:
                    member.name = self.text(member.name)
                    member.linkname = self.text(member.linkname)
                    member.pax_headers = self.clean(member.pax_headers)
                    content = None
                    if member.isfile():
                        raw = self.filtered(src.extractfile(member).read(), member.name)
                        member.size = len(raw)
                        content = io.BytesIO(raw)
                    dst.addfile(member, content)
            return target.getvalue()
        if b'\0' in data and not name.endswith(('.log', '.out', '.txt')):
            # Native restart files sometimes contain fixed-width absolute paths.
            # Only remove identity-bearing path components, preserving offsets.
            root = self.workspace.encode()
            data = re.sub(re.escape(root) + rb'(?=/|\x00|$)', b'/' * len(root), data)
            for label in self.names:
                part = rb'(/workspaces/)[^/\x00\r\n]{0,120}' + re.escape(label.encode())
                data = re.sub(part, lambda m: m[1].ljust(len(m[0]), b'/'), data, flags=re.I)
            if self.contains(data):
                raise ValueError('Identity outside a recognized binary path')
            return data
        text = data.decode('utf-8', errors='surrogateescape')
        if name.endswith('.jsonl'):
            return b''.join(self.filtered(line, 'row.json').rstrip(b'\r\n') + b'\n'
                            for line in data.splitlines())
        if name.endswith('.json') or text.lstrip().startswith('{'):
            try:
                value = json.loads(text)
            except ValueError:
                pass
            else:
                return json.dumps(self.clean(value), ensure_ascii=True,
                                  indent=None if name == 'row.json' else 2).encode() + b'\n'
        lines = [line for line in text.splitlines(keepends=True)
                 if not (self.pattern.search(line) and re.match(
                     r'^\s*(?:[#* -]*)(?:model(?: name)?|agent(?: model)?|模型(?:名称)?)\s*[:：=]',line,re.I))]
        return self.text(''.join(lines)).encode('utf-8', errors='surrogateescape')

    def sanitize(self, path):
        # Read in chunks: native chemistry logs can be several GB.
        size = max(map(len, self.needles))
        tail = b''
        with path.open('rb') as f:
            for block in iter(lambda: f.read(1024 * 1024), b''):
                buf = tail + block.lower()
                if buf.startswith((b'pk\x03\x04', b'\x1f\x8b')) or any(n in buf for n in self.needles):
                    break
                tail = buf[-size:]
            else:
                return False
        data = path.read_bytes()
        result = self.filtered(data, path.name)
        if self.contains(result):
            raise ValueError('Identity remains in judge evidence')
        if result == data:
            return False
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
            tmp.write(result)
        os.replace(tmp.name, path)
        return True
