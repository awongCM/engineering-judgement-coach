import logging

from backend.logging_config import KeyValueFormatter, configure_logging


def _record(message: str) -> logging.LogRecord:
    return logging.LogRecord("twin.test", logging.INFO, __file__, 1, message, None, None)


def test_formats_extra_fields_as_sorted_key_value_pairs() -> None:
    record = _record("personas loaded")
    record.personas = "java@1.0.0,python@1.0.0"
    record.default_persona = "python"

    output = KeyValueFormatter().format(record)

    assert output.endswith(
        "INFO twin.test personas loaded default_persona=python personas=java@1.0.0,python@1.0.0"
    )


def test_formats_plain_message_without_trailing_pairs() -> None:
    output = KeyValueFormatter().format(_record("hello"))

    assert output.endswith("INFO twin.test hello")


def test_configure_logging_is_idempotent_and_sets_level() -> None:
    root = logging.getLogger()
    original_level = root.level
    try:
        configure_logging("DEBUG")
        configure_logging("WARNING")

        ours = [h for h in root.handlers if isinstance(h.formatter, KeyValueFormatter)]
        assert len(ours) == 1
        assert root.level == logging.WARNING
    finally:
        root.handlers = [h for h in root.handlers if not isinstance(h.formatter, KeyValueFormatter)]
        root.setLevel(original_level)
