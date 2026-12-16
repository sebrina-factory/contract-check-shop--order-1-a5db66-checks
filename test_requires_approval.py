from app.rules import HELPERS


def _f():
    assert 'requires_approval' in HELPERS, 'helper requires_approval is not registered'
    return HELPERS['requires_approval']['fn']


def test_requires_approval_example_0():
    assert _f()(**{'refund_cents': 100, 'limit_cents': 0}) == True

def test_requires_approval_example_1():
    assert _f()(**{'refund_cents': 0, 'limit_cents': 0}) == False

def test_requires_approval_example_2():
    assert _f()(**{'refund_cents': 500, 'limit_cents': 0}) == True


# --- examiner's edge cases ---
def test_refund_greater_than_limit():
    assert _f()(refund_cents=1, limit_cents=0) is True


def test_refund_equal_to_limit():
    assert _f()(refund_cents=100, limit_cents=100) is False


def test_refund_less_than_limit():
    assert _f()(refund_cents=99, limit_cents=100) is False


def test_zero_refund_zero_limit():
    assert _f()(refund_cents=0, limit_cents=0) is False


def test_zero_refund_positive_limit():
    assert _f()(refund_cents=0, limit_cents=10) is False


def test_positive_refund_zero_limit():
    assert _f()(refund_cents=10, limit_cents=0) is True


def test_large_numbers_just_above_limit():
    assert _f()(refund_cents=1_000_000_001, limit_cents=1_000_000_000) is True


def test_large_numbers_exact_limit():
    assert _f()(refund_cents=1_000_000_000, limit_cents=1_000_000_000) is False


def test_negative_refund_and_limit():
    # Both negative, but refund is greater (less negative) than limit
    assert _f()(refund_cents=-5, limit_cents=-10) is True


def test_negative_limit():
    # Positive refund with a negative limit should always require approval
    assert _f()(refund_cents=5, limit_cents=-1) is True
