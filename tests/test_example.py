"""Example test module."""

from my_project import __version__


def test_version():
    """Test that version is set."""
    assert __version__ == "0.1.0"
