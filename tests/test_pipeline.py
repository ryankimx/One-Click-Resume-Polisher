from src.pipeline import normalize_bullets, upgrade_verbs


def test_normalize_bullets_basic():
    inp = ["* a", "- b", "c"]
    out = normalize_bullets(inp)
    assert out == ["- a", "- b", "- c"]


def test_upgrade_verbs():
    t = "helped team and Worked on api"
    out = upgrade_verbs(t)
    assert "contributed to" in out
    assert "Delivered" in out

