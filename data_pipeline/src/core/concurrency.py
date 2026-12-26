from __future__ import annotations

import queue
import threading
from concurrent.futures import Future, ThreadPoolExecutor, as_completed
from typing import Callable, TypeVar, cast

InputT = TypeVar("InputT")
OutputT = TypeVar("OutputT")
CompletionCallback = Callable[[int, int, int, InputT, OutputT], None]


def ordered_parallel_map(
    function: Callable[[InputT], OutputT],
    items: list[InputT],
    *,
    max_workers: int = 1,
    on_complete: CompletionCallback[InputT, OutputT] | None = None,
) -> list[OutputT]:
    """Run independent work concurrently while preserving input order in the result."""
    workers = max(1, int(max_workers))
    total = len(items)
    if workers == 1 or total < 2:
        output = []
        for index, item in enumerate(items):
            result = function(item)
            output.append(result)
            if on_complete is not None:
                on_complete(index + 1, total, index, item, result)
        return output

    output: list[OutputT | None] = [None] * total
    executor = ThreadPoolExecutor(max_workers=min(workers, total))
    futures: dict[Future[OutputT], tuple[int, InputT]] = {
        executor.submit(function, item): (index, item) for index, item in enumerate(items)
    }
    try:
        for completed, future in enumerate(as_completed(futures), start=1):
            index, item = futures[future]
            result = future.result()
            output[index] = result
            if on_complete is not None:
                on_complete(completed, total, index, item, result)
    except BaseException:
        for future in futures:
            future.cancel()
        executor.shutdown(wait=True, cancel_futures=True)
        raise
    executor.shutdown(wait=True)
    return cast(list[OutputT], output)


def ordered_pipeline_map(
    functions: list[Callable[[object], object]],
    items: list[InputT],
    *,
    max_workers: list[int],
    buffer_size: int = 1,
) -> list[OutputT]:
    """Run dependent stages in separate bounded pools while preserving order.

    A boundary semaphore counts work queued or running in the next stage.  Future
    callbacks never wait for a boundary slot: they release their inbound slot and
    enqueue the continuation for a dedicated dispatcher thread.  This is
    important when an upstream pool has one worker; blocking its completion
    callback on a saturated downstream pool otherwise deadlocks the pipeline.
    """

    if not functions:
        raise ValueError("ordered_pipeline_map requires at least one stage")
    if len(functions) != len(max_workers):
        raise ValueError("max_workers must provide one value per pipeline stage")
    if any(int(value) < 1 for value in max_workers):
        raise ValueError("pipeline stage workers must be positive")
    if int(buffer_size) < 1:
        raise ValueError("pipeline buffer_size must be positive")
    if not items:
        return []

    executors = [ThreadPoolExecutor(max_workers=int(value)) for value in max_workers]
    boundaries = [threading.BoundedSemaphore(int(buffer_size)) for _ in functions[:-1]]
    continuation_queues: list[queue.Queue[object]] = [queue.Queue() for _ in functions[:-1]]
    stop_dispatchers = threading.Event()
    dispatcher_sentinel = object()
    completions: list[Future[object]] = [Future() for _ in items]
    submitted: list[Future[object]] = []
    state_lock = threading.Lock()
    aborted = threading.Event()
    abort_error: list[BaseException | None] = [None]

    def fail(item_index: int, exc: BaseException) -> None:
        with state_lock:
            if abort_error[0] is None:
                abort_error[0] = exc
            aborted.set()
            if not completions[item_index].done():
                completions[item_index].set_exception(exc)

    def submit(stage_index: int, item_index: int, value: object, inbound=None) -> None:
        if aborted.is_set():
            if inbound is not None:
                inbound.release()
            fail(item_index, abort_error[0] or RuntimeError("pipeline execution aborted"))
            return
        try:
            future = executors[stage_index].submit(functions[stage_index], value)
        except BaseException as exc:
            if inbound is not None:
                inbound.release()
            fail(item_index, exc)
            return
        with state_lock:
            submitted.append(future)

        def completed(stage_future: Future[object]) -> None:
            if inbound is not None:
                inbound.release()
            try:
                result = stage_future.result()
                if stage_index == len(functions) - 1:
                    if not completions[item_index].done():
                        completions[item_index].set_result(result)
                    return
                if aborted.is_set():
                    fail(item_index, abort_error[0] or RuntimeError("pipeline execution aborted"))
                    return
                # Never wait for the downstream boundary in this callback.  A
                # callback runs in the completing executor's worker thread; a
                # synchronous acquire here can occupy the only worker in a
                # stage while the downstream stage is waiting on a long request.
                continuation_queues[stage_index].put((item_index, result))
            except BaseException as exc:
                fail(item_index, exc)

        future.add_done_callback(completed)

    def dispatch(stage_index: int) -> None:
        """Forward completed results without occupying an upstream worker."""

        inbound = boundaries[stage_index]
        continuations = continuation_queues[stage_index]
        while not stop_dispatchers.is_set():
            try:
                entry = continuations.get(timeout=0.2)
            except queue.Empty:
                continue
            if entry is dispatcher_sentinel:
                return
            item_index, result = cast(tuple[int, object], entry)
            acquired = False
            while not stop_dispatchers.is_set():
                # Use a timed acquire so shutdown can interrupt a dispatcher
                # waiting behind a genuinely stalled downstream stage.
                if inbound.acquire(timeout=0.2):
                    acquired = True
                    break
            if not acquired:
                return
            submit(stage_index + 1, item_index, result, inbound)

    dispatchers = [
        threading.Thread(
            target=dispatch,
            args=(stage_index,),
            name=f"ordered-pipeline-dispatch-{stage_index}",
            daemon=True,
        )
        for stage_index in range(len(functions) - 1)
    ]
    for dispatcher in dispatchers:
        dispatcher.start()

    try:
        for index, item in enumerate(items):
            submit(0, index, item)
        output: list[object | None] = [None] * len(items)
        indices = {completion: index for index, completion in enumerate(completions)}
        first_error: BaseException | None = None
        for completion in as_completed(completions):
            index = indices[completion]
            try:
                output[index] = completion.result()
            except BaseException as exc:
                first_error = exc
                aborted.set()
                break
        if first_error is not None:
            raise first_error
        return cast(list[OutputT], output)
    finally:
        aborted.set()
        stop_dispatchers.set()
        for continuations in continuation_queues:
            continuations.put(dispatcher_sentinel)
        with state_lock:
            pending = list(submitted)
        for future in pending:
            future.cancel()
        for executor in executors:
            executor.shutdown(wait=True, cancel_futures=True)
        for dispatcher in dispatchers:
            dispatcher.join(timeout=2)


__all__ = ["ordered_parallel_map", "ordered_pipeline_map"]
