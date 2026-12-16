from app.rules import HELPERS


def _f():
    assert 'is_valid_ticket' in HELPERS, 'helper is_valid_ticket is not registered'
    return HELPERS['is_valid_ticket']['fn']


def test_is_valid_ticket_example_0():
    assert _f()(**{'ticket_id': 't1', 'order_id': 'o1'}) == True

def test_is_valid_ticket_example_1():
    assert _f()(**{'ticket_id': '', 'order_id': 'o1'}) == False

def test_is_valid_ticket_example_2():
    assert _f()(**{'ticket_id': 't1', 'order_id': ''}) == False


# --- examiner's edge cases ---
def test_both_nonempty():
    assert _f()(ticket_id="t1", order_id="o1") is True


def test_ticket_empty():
    assert _f()(ticket_id="", order_id="o1") is False


def test_order_empty():
    assert _f()(ticket_id="t1", order_id="") is False


def test_both_empty():
    assert _f()(ticket_id="", order_id="") is False


def test_single_character_ids():
    assert _f()(ticket_id="a", order_id="b") is True


def test_whitespace_ids():
    # whitespace counts as non‑empty
    assert _f()(ticket_id=" ", order_id="\t") is True


def test_long_ids():
    long_id = "x" * 1000
    assert _f()(ticket_id=long_id, order_id=long_id) is True


def test_special_character_ids():
    assert _f()(ticket_id="!@#$%^", order_id="&*()_+") is True


def test_numeric_string_ids():
    assert _f()(ticket_id="12345", order_id="67890") is True
