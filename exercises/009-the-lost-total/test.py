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


@pytest.mark.it("The program should run without errors and print 12")
def test_output(capsys):
    load_app()
    lines = printed_lines(capsys)
    assert lines == ["12"], f"The program should print 12, but it printed {lines}"


@pytest.mark.it("calculate_total(4, 3) should return 12")
def test_case_1():
    assert_returns(get_function("calculate_total")(4, 3), 12, "calculate_total(4, 3)")


@pytest.mark.it("calculate_total(2.5, 2) should return 5.0")
def test_case_2():
    assert_returns(get_function("calculate_total")(2.5, 2), 5.0, "calculate_total(2.5, 2)")


@pytest.mark.it("You should not use the word global")
def test_no_global():
    assert not [n for n in ast.walk(read_tree()) if isinstance(n, ast.Global)], "Solve it with a parameter and return, without global"
