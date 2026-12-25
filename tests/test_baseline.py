import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "host"))
from baseline import Baseline


def test_hard_ceiling_without_history():
    assert Baseline().check(500)


def test_spike_is_flagged_and_not_learned():
    b = Baseline()
    for _ in range(30):
        assert not b.check(5)
    assert b.check(60)
    assert 60 not in b.history
