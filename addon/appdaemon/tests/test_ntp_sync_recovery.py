from unittest.mock import Mock

import pytest

import backend as backend_module
from protocol import HeartbeatIn, MessageId, NtpSyncIn, Code, Timestamp, WifiType
from test_state_coordinator import FakeLogger


class Ad:
    def __init__(self):
        self.timers = []

    def run_in(self, callback, delay, **kwargs):
        self.timers.append((callback, delay, kwargs))
        return len(self.timers)

    def cancel_timer(self, _handle, _silent=False):
        pass


class Clock:
    ms = 1_800_000_000_000

    def timestamp(self):
        return Timestamp.from_timestamp_epoch_ms(self.ms)


@pytest.fixture
def ntp(monkeypatch):
    clock = Clock()
    monkeypatch.setattr(Timestamp, "now", staticmethod(clock.timestamp))
    backend = backend_module.Backend()
    backend.ad = Ad()
    backend.logger = FakeLogger()
    backend.client = Mock()
    backend.heartbeat_watchdog = Mock()
    backend.is_online = True
    backend.last_heartbeat_count = 1
    backend.ntp_sync_pending_message_id = None
    backend.ntp_sync_timeout_handle = None
    backend.ntp_sync_unresolved = False
    backend._recovery_start = None
    statuses = []
    backend.ntp_sync_status_callback = statuses.append
    return backend, clock, statuses


def heartbeat(backend, clock, *, offset_ms=0):
    backend.last_heartbeat_count += 1
    backend._heartbeat_cb(HeartbeatIn(
        timestamp=Timestamp.from_timestamp_epoch_ms(clock.ms + offset_ms),
        count=backend.last_heartbeat_count, rssi=-50, wifi_type=WifiType.TYPE_0,
    ))


def time_out_pending_sync(backend):
    callback, _delay, kwargs = backend.ad.timers[-1]
    callback(kwargs)


def test_timed_out_sync_clears_on_next_in_sync_heartbeat(ntp):
    backend, clock, statuses = ntp
    backend._request_ntp_sync()
    time_out_pending_sync(backend)
    assert statuses == [False]

    clock.ms += 51_000
    heartbeat(backend, clock)

    assert statuses == [False, True]
    assert not backend.ntp_sync_unresolved
    assert backend.client.ntp_sync_send.call_count == 1


def test_failed_sync_retries_while_drift_persists(ntp):
    backend, clock, statuses = ntp
    backend._request_ntp_sync()
    time_out_pending_sync(backend)

    clock.ms += 51_000
    heartbeat(backend, clock, offset_ms=-60_000)

    assert statuses == [False]
    assert backend.client.ntp_sync_send.call_count == 2
    assert backend.ntp_sync_pending_message_id is not None

    message_id = backend.ntp_sync_pending_message_id
    backend._ntp_sync_cb(NtpSyncIn(
        message_id=MessageId(message_id), code=Code.OK, timestamp=clock.timestamp(),
    ))
    assert statuses == [False, True]
    assert not backend.ntp_sync_unresolved


def test_heartbeat_does_not_report_without_prior_failure(ntp):
    backend, clock, statuses = ntp
    heartbeat(backend, clock)
    heartbeat(backend, clock, offset_ms=-60_000)
    assert statuses == []
    backend.client.ntp_sync_send.assert_not_called()


def test_heartbeat_waits_for_pending_retry(ntp):
    backend, clock, statuses = ntp
    backend._request_ntp_sync()
    time_out_pending_sync(backend)
    heartbeat(backend, clock, offset_ms=-60_000)
    heartbeat(backend, clock, offset_ms=-60_000)
    assert backend.client.ntp_sync_send.call_count == 2
    assert statuses == [False]
