"""Stdlib logging with `key=value` structured fields taken from `extra={...}`."""

import logging

_HANDLER_NAME = "ai-engineering-twin"
_STANDARD_RECORD_ATTRS = frozenset(vars(logging.LogRecord("", 0, "", 0, "", None, None))) | {
    "message",
    "asctime",
    "color_message",
}


class KeyValueFormatter(logging.Formatter):
    def __init__(self) -> None:
        super().__init__(fmt="%(asctime)s %(levelname)s %(name)s %(message)s")

    def formatMessage(self, record: logging.LogRecord) -> str:
        base = super().formatMessage(record)
        extras = {
            key: value for key, value in vars(record).items() if key not in _STANDARD_RECORD_ATTRS
        }
        if not extras:
            return base
        pairs = " ".join(f"{key}={value}" for key, value in sorted(extras.items()))
        return f"{base} {pairs}"


def configure_logging(level: str) -> None:
    """Install one key=value handler on the root logger, replacing any previous one."""
    handler = logging.StreamHandler()
    handler.set_name(_HANDLER_NAME)
    handler.setFormatter(KeyValueFormatter())
    root = logging.getLogger()
    root.handlers = [h for h in root.handlers if h.get_name() != _HANDLER_NAME] + [handler]
    root.setLevel(level)
