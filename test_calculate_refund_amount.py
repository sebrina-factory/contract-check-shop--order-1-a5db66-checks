from app.rules import HELPERS


def _f():
    assert 'calculate_refund_amount' in HELPERS, 'helper calculate_refund_amount is not registered'
    return HELPERS['calculate_refund_amount']['fn']


def test_calculate_refund_amount_example_0():
    assert _f()(**{'requested_cents': 1500}) == 1500

def test_calculate_refund_amount_example_1():
    assert _f()(**{'requested_cents': 500}) == 500

def test_calculate_refund_amount_example_2():
    assert _f()(**{'requested_cents': 0}) == 0


# --- examiner's edge cases ---
def test_refund_zero():
    _f = calculate_refund_amount
    assert _f(requested_cents=0) == 0


def test_refund_basic_examples():
    _f = calculate_refund_amount
    assert _f(requested_cents=1500) == 1500
    assert _f(requested_cents=500) == 500


def test_refund_boundary_one():
    _f = calculate_refund_amount
    # just before a typical small limit
    assert _f(requested_cents=1) == 1
    # exactly at a typical small limit
    assert _f(requested_cents=2) == 2
    # just after that limit
    assert _f(requested_cents=3) == 3


def test_refund_large_boundary():
    _f = calculate_refund_amount
    # just before a large 32‑bit signed int limit
    max_int_minus_one = 2**31 - 2
    assert _f(requested_cents=max_int_minus_one) == max_int_minus_one
    # exactly at the limit
    max_int = 2**31 - 1
    assert _f(requested_cents=max_int) == max_int
    # just after the limit (Python ints are unbounded, but we test the next value)
    assert _f(requested_cents=max_int + 1) == max_int + 1


def test_refund_negative_amount():
    _f = calculate_refund_amount
    # negative values are not prohibited by the rule; they should be returned unchanged
    assert _f(requested_cents=-1) == -1
    assert _f(requested_cents=-1000) == -1000


def test_refund_non_int_raises_type_error():
    _f = calculate_refund_amount
    try:
        _f(requested_cents="100")
    except Exception as e:
        assert isinstance(e, TypeError)
    else:
        assert False, "TypeError expected when passing a non‑int"
