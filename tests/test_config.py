import pytest

from src.config import get_api_key
from src.exceptions import APIKeyError


@pytest.mark.parametrize(
    "api_key",
    [
        "test_api_key_001",
        "test_api_key_002",
        "another_fake_key",
    ]
)
def test_get_api_key_success(monkeypatch, api_key):
    monkeypatch.setenv("DEEPSEEK_API_KEY", api_key)

    result = get_api_key()

    assert result == api_key


def test_get_api_key_missing(monkeypatch):
    monkeypatch.delenv(
        "DEEPSEEK_API_KEY",
        raising=False
    )

    with pytest.raises(APIKeyError):
        get_api_key()
