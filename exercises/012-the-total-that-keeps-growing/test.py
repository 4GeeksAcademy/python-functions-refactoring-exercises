import ast
import importlib.util
import os

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except NameError as error:
        pytest.fail(f"app.py stops with an error: {error}")
    return module


def get_function(name):
    function = getattr(load_app(), name, None)
    assert callable(function), f"Define a function called {name} in app.py"
    return function


def read_tree():
    with open(APP_PATH, encoding="utf-8") as fh:
        return ast.parse(fh.read())


def printed_lines(capsys):
    return [line.strip() for line in capsys.readouterr().out.splitlines() if line.strip()]


def assert_returns(result, expected, call):
    assert result is not None, f"{call} returned None. Did you forget the return statement?"
    assert result == pytest.approx(expected), f"{call} should return {expected!r}, but it returned {result!r}"


@pytest.mark.it("The program should print 30 and 6")
def test_output(capsys):
    load_app()
    lines = printed_lines(capsys)
    assert lines == ["30", "6"], f"The program should print 30 and 6, but it printed {lines}"


@pytest.mark.it("order_total(1, 2, 3) should return 6 every time")
def test_same_result():
    order_total = get_function("order_total")
    assert_returns(order_total(1, 2, 3), 6, "order_total(1, 2, 3)")
    assert_returns(order_total(1, 2, 3), 6, "The second call to order_total(1, 2, 3)")


@pytest.mark.it("order_total(0.5, 0, 2) should return 2.5")
def test_other_values():
    assert_returns(get_function("order_total")(0.5, 0, 2), 2.5, "order_total(0.5, 0, 2)")


@pytest.mark.it("order_total should return the value, not print it")
def test_does_not_print(capsys):
    order_total = get_function("order_total")
    capsys.readouterr()
    order_total(1, 2, 3)
    assert printed_lines(capsys) == [], "Leave print() outside order_total"


@pytest.mark.it("You should not use the word global")
def test_no_global():
    assert not [n for n in ast.walk(read_tree()) if isinstance(n, ast.Global)], "Solve it with a parameter and return, without global"
