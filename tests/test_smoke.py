from pathlib import Path


def test_smoke_file():
    assert Path("smoke.txt").read_text(encoding="utf-8").strip()
