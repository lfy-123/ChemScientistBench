"""Bounded accounting recovery, without changing scientific time or sessions."""
import time

from chemistry_toolbox.src import research_time as clock

WAIT_SECONDS = 600


class TimingRecovery:
    def __init__(self, store):
        self.store = store
        self.state = store.get_record('timing_recovery', 'state', {})
        self.recovered_at = None

    def poll(self, *, checkpoint=False):
        try:
            value = (clock.ledger(self.store).checkpoint() if checkpoint
                     else clock.snapshot(self.store, cached=True))
        except clock.TimingUnavailable as exc:
            writer = clock.ledger(self.store)
            writer.wake.set()
            if not self.state.get('unavailable_since'):
                self.state = {'unavailable_since': time.time(), 'message': str(exc),
                              **writer.diagnostic()}
                self.store.put_record('timing_recovery', 'state', self.state)
            exc.outage_started_at = self.state['unavailable_since']
            if time.time() - exc.outage_started_at >= WAIT_SECONDS:
                raise
            return None
        if self.state.get('unavailable_since'):
            self.recovered_at = time.time()
            self.state = {'recovered_at': self.recovered_at,
                          'unavailable_seconds': self.recovered_at - self.state['unavailable_since']}
            self.store.put_record('timing_recovery', 'state', self.state)
        return value

    def wait(self, runner, *, checkpoint=False):
        while True:
            control = self.store.get_record('control', 'current', {})
            if runner._stop_requested or control.get('command') in {'pause', 'cancel'}:
                return None
            value = self.poll(checkpoint=checkpoint)
            if value is not None:
                return value
            time.sleep(.2)

    def unavailable(self, exc):
        """Last confirmed data is diagnostic only, never a usable budget."""
        return {'policy': clock.POLICY, 'error': str(exc), 'available': False,
                **clock.ledger(self.store).diagnostic()}
