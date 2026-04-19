from dev_setup_notes import format_note


def test_format_note() -> None:
    assert format_note("ready") == "Setup note: ready"
