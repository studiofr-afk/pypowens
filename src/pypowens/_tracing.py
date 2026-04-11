"""Optional OpenTelemetry tracing support.

If opentelemetry-api is installed, HTTP requests are automatically traced.
If not, all tracing helpers are silent no-ops — no dependency required.
"""

from __future__ import annotations

from contextlib import contextmanager
from typing import Any, Iterator

try:
    from opentelemetry import trace
    from opentelemetry.trace import StatusCode

    _tracer = trace.get_tracer("pypowens")
    _HAS_OTEL = True
except ImportError:
    _HAS_OTEL = False
    _tracer = None  # type: ignore[assignment]
    StatusCode = None  # type: ignore[assignment, misc]


@contextmanager
def trace_request(method: str, url: str) -> Iterator[Any]:
    """Create an OpenTelemetry span for an HTTP request.

    Yields the span object (or ``None`` if OTel is not installed).
    The caller is responsible for setting response attributes on the span.
    """
    if not _HAS_OTEL or _tracer is None:
        yield None
        return

    with _tracer.start_as_current_span(
        f"HTTP {method}",
        attributes={
            "http.request.method": method,
            "url.full": url,
        },
    ) as span:
        yield span


def record_response(span: Any, status_code: int) -> None:
    """Record HTTP response attributes on the span."""
    if span is None or not _HAS_OTEL:
        return
    span.set_attribute("http.response.status_code", status_code)
    if status_code >= 400:
        span.set_status(StatusCode.ERROR, f"HTTP {status_code}")


def record_exception(span: Any, exc: BaseException) -> None:
    """Record an exception on the span."""
    if span is None or not _HAS_OTEL:
        return
    span.set_status(StatusCode.ERROR, str(exc))
    span.record_exception(exc)
