import pytest


@pytest.fixture(autouse=True)
def isolated_sync_state(tmp_path, monkeypatch):
    monkeypatch.setenv("SYNC_STATE_DIR", str(tmp_path / "sync_state"))
