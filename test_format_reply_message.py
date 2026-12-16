from app.rules import HELPERS


def _f():
    assert 'format_reply_message' in HELPERS, 'helper format_reply_message is not registered'
    return HELPERS['format_reply_message']['fn']


def test_format_reply_message_example_0():
    assert _f()(**{'refund_cents': 1500, 'sign_off': 'Support'}) == 'Refunded $15.00. Support'

def test_format_reply_message_example_1():
    assert _f()(**{'refund_cents': 500, 'sign_off': 'Support'}) == 'Refunded $5.00. Support'

def test_format_reply_message_example_2():
    assert _f()(**{'refund_cents': 0, 'sign_off': 'Support'}) == 'Refunded $0.00. Support'


# --- examiner's edge cases ---
def test_zero_refund():
    assert _f()(refund_cents=0, sign_off="Support") == "Refunded $0.00. Support"


def test_refund_one_cent():
    assert _f()(refund_cents=1, sign_off="Team") == "Refunded $0.01. Team"


def test_refund_typical_amount():
    assert _f()(refund_cents=12345, sign_off="HelpDesk") == "Refunded $123.45. HelpDesk"


def test_refund_large_amount():
    assert _f()(refund_cents=9_999_999, sign_off="Support") == "Refunded $99999.99. Support"


def test_sign_off_empty_string():
    assert _f()(refund_cents=500, sign_off="") == "Refunded $5.00. "


def test_sign_off_whitespace():
    assert _f()(refund_cents=250, sign_off="   ") == "Refunded $2.50.    "


def test_negative_refund_amount():
    # Even though negative refunds may be nonsensical, the function should format the value literally.
    assert _f()(refund_cents=-100, sign_off="Support") == "Refunded $-1.00. Support"
