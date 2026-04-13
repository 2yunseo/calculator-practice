import pytest
from calculator import subtract

# ─── 뺄셈 ────────────────────────────────
class TestSubtract:
    def test_subtract_basic(self):
        assert subtract(10, 4) == 6

    def test_subtract_negative_result(self):
        assert subtract(3, 7) == -4