"""Tests for app/app.py using plain assert statements.

Run from the repository root:   python tests/test_app.py
No pytest needed (but pytest will also find and run these).
Rule: one test for every check, rule and response.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "app"))
import app  # noqa: E402


# ---- Step 2: Checks ----
def test_check_accepts_number_in_range():
    assert app.check_number("3", 1, 5) == (3, None)
    assert app.check_number(" 5 ", 1, 5) == (5, None)


def test_check_rejects_text_and_decimals():
    for bad in ["abc", "", "2.5"]:
        value, problem = app.check_number(bad, 1, 5)
        assert value is None and "whole number" in problem


def test_check_rejects_out_of_range():
    for bad in ["0", "9", "-1"]:
        value, problem = app.check_number(bad, 1, 5)
        assert value is None and "from 1 to 5" in problem


def test_ask_number_asks_again_until_valid():
    answers = iter(["9", "abc", "4"])
    assert app.ask_number("? ", 1, 5, ask=lambda q: next(answers)) == 4


# ---- Step 3: Model ----
def test_predict_returns_label_and_confidence():
    label, confidence = app.predict({"dryness": 5, "days_since_water": 4})
    assert label in ("yes", "no")
    assert 0.0 <= confidence <= 1.0


# ---- Step 4: Rules ----
def test_rule_low_confidence_gives_not_sure():
    assert app.apply_rules({"days_since_water": 2}, "yes", 0.3) == "not_sure"


def test_rule_safety_limit_one_week():
    assert app.apply_rules({"days_since_water": 10}, "no", 0.99) == "yes"


def test_rule_unknown_label_is_error():
    assert app.apply_rules({"days_since_water": 1}, "maybe", 0.99) == "error"


# ---- Step 5: Responses (one per outcome) ----
def test_every_outcome_has_a_message():
    for outcome in ["yes", "no", "not_sure", "error"]:
        assert app.respond(outcome) == app.RESPONSES[outcome]
    assert app.respond("anything else") == app.RESPONSES["error"]


def test_examples_end_to_end():
    # The same 3 examples as the README table.
    assert app.run_once({"dryness": 5, "days_since_water": 4}) == app.RESPONSES["yes"]
    assert app.run_once({"dryness": 1, "days_since_water": 1}) == app.RESPONSES["no"]
    assert app.run_once({"dryness": 3, "days_since_water": 3}) == app.RESPONSES["not_sure"]


if __name__ == "__main__":
    tests = [(name, fn) for name, fn in sorted(globals().items()) if name.startswith("test_") and callable(fn)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print("PASS", name)
        except AssertionError as error:
            failed += 1
            print("FAIL", name, error)
    print(f"{len(tests) - failed} of {len(tests)} tests passed.")
    sys.exit(1 if failed else 0)
