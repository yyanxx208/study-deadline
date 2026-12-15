import sys; sys.path.insert(0, "src")
from deadline import load, save
def test_roundtrip(tmp_path, monkeypatch):
    import deadline; monkeypatch.setattr(deadline, "DB", str(tmp_path/"db.json"))
    deadline.save([{"course":"微积分","title":"作业","due":"2026-12-20 16:35","done":False}])
    assert deadline.load()[0]["course"] == "微积分"
