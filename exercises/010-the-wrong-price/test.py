import importlib.util
import os

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def assert_returns(result, expected, call):
    assert result is not None, f"{call} returned None. Did you forget the return statement?"
    assert result == pytest.approx(expected), f"{call} should return {expected!r}, but it returned {result!r}"


@pytest.mark.it("The function final_price should exist")
def test_function_exists():
    app = load_app()
    assert callable(getattr(app, "final_price", None)), "Keep the function called final_price in app.py"


@pytest.mark.it("final_price(100) should return 80.0")
def test_case_1():
    app = load_app()
    assert_returns(app.final_price(100), 80.0, "final_price(100)")


@pytest.mark.it("final_price(50) should return 40.0")
def test_case_2():
    app = load_app()
    assert_returns(app.final_price(50), 40.0, "final_price(50)")


@pytest.mark.it("final_price(12.5) should return 10.0")
def test_case_3():
    app = load_app()
    assert_returns(app.final_price(12.5), 10.0, "final_price(12.5)")


@pytest.mark.it("The result should not depend on the variable price")
def test_ignores_outside_price():
    app = load_app()
    app.price = 999
    result = app.final_price(50)
    assert result == pytest.approx(40.0), "final_price still uses the variable price created outside the function"
