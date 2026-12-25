import pytest


@pytest.fixture(autouse=True)
def isolated_sync_state(tmp_path, monkeypatch):
    monkeypatch.setenv("SYNC_STATE_DIR", str(tmp_path / "sync_state"))


@pytest.fixture(autouse=True)
def no_saved_lists_between_tests():
    """The server keeps ByteXL's big lists and the question index between requests; each test starts without them."""
    try:
        import server
    except Exception:
        yield
        return
    def forget():
        server._LIST_CACHE.clear()
        server._UPLOADER.clear()
        server._QI.update(at=0.0, title={}, dups=set(), id={}, running=False, error="")
    forget()
    yield
    forget()
