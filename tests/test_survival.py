"""Unit tests for survival classification — synthetic fixtures only, clearly
labelled as such; never presented as live data."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from longtail_lifespan.survival import classify, is_pump_token


def pool(reserve, vol24, dex="pumpswap", mint="So11111111111111111111111111111111111111112"):
    return {
        "attributes": {"reserve_in_usd": reserve, "volume_usd": {"h24": vol24}},
        "relationships": {
            "dex": {"data": {"id": dex}},
            "base_token": {"data": {"id": f"solana_{mint}"}},
        },
    }


def test_alive():
    assert classify(pool("6000", "10")) == "alive"


def test_dormant():
    assert classify(pool("6000", "0")) == "dormant"


def test_dead():
    assert classify(pool("4999", "100")) == "dead"


def test_unknown_when_api_returns_null():
    assert classify(pool(None, "10")) == "unknown"
    assert classify(pool("6000", None)) == "unknown"


def test_pump_token_detection():
    assert is_pump_token(pool("1", "1", mint="ABCpump")) is True
    assert is_pump_token(pool("1", "1")) is False
