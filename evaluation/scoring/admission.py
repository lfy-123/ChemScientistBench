"""Shared admission slots for native Judges across scoring servers."""
from contextlib import contextmanager
import fcntl
import os
from pathlib import Path
import time


@contextmanager
def judge_slot(stop_event=None):
    root = Path(__file__).resolve().parents[2] / 'outputs/judge_slots_100'
    root.mkdir(parents=True, exist_ok=True)
    while True:
        if stop_event is not None and stop_event.is_set():
            raise RuntimeError('Judge interrupted while waiting for a scoring slot')
        for offset in range(100):
            handle = (root / f'{(os.getpid() + offset) % 100:03d}.lock').open('a+')
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                handle.close()
                continue
            try:
                yield
            finally:
                fcntl.flock(handle, fcntl.LOCK_UN)
                handle.close()
            return
        time.sleep(1)
