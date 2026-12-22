
from app.business_logic.audit_log_tracker import (
    LogEntry,
    MemoryLogTracker
)


def test_record_log():
    tracker = MemoryLogTracker()

    entry = LogEntry(
        ip_address="127.0.0.1",
        endpoint="/health",
        status_code=200
    )

    tracker.record_log(entry)

    assert len(tracker.history) == 1
    assert tracker.history[0].endpoint == "/health"


def test_frequency_by_status():
    tracker = MemoryLogTracker()

    tracker.record_log(
        LogEntry("127.0.0.1", "/health", 200)
    )
    tracker.record_log(
        LogEntry("127.0.0.1", "/menus", 200)
    )
    tracker.record_log(
        LogEntry("127.0.0.1", "/not-found", 404)
    )
    tracker.record_log(
        LogEntry("127.0.0.1", "/error", 500)
    )

    frequency = tracker.get_frequency_by_status()

    assert frequency[200] == 2
    assert frequency[404] == 1
    assert frequency[500] == 1


def test_unique_ip_addresses():
    tracker = MemoryLogTracker()

    tracker.record_log(
        LogEntry("127.0.0.1", "/health", 200)
    )
    tracker.record_log(
        LogEntry("127.0.0.1", "/menus", 200)
    )
    tracker.record_log(
        LogEntry("192.168.1.10", "/orders", 200)
    )

    summary = tracker.get_summary()

    assert summary["unique_ip_count"] == 2


def test_endpoints_by_status():
    tracker = MemoryLogTracker()

    tracker.record_log(
        LogEntry("127.0.0.1", "/health", 200)
    )
    tracker.record_log(
        LogEntry("127.0.0.1", "/not-found", 404)
    )

    summary = tracker.get_summary()

    assert "/health" in summary["endpoints_by_status"][200]
    assert "/not-found" in summary["endpoints_by_status"][404]


def test_total_request():
    tracker = MemoryLogTracker()

    tracker.record_log(
        LogEntry("127.0.0.1", "/health", 200)
    )
    tracker.record_log(
        LogEntry("127.0.0.1", "/menus", 200)
    )

    summary = tracker.get_summary()

    assert summary["total_request"] == 2
