import ast
import importlib.util
import os

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")
EXPECTED_OUTPUT = ["Order 1: $21.50", "Order 2: $19.50", "Order 3: $40.00", "Order 4: $30.00"]


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def get_function():
    function = getattr(load_app(), "order_total", None)
    assert callable(function), "Define a function called order_total in app.py"
    return function


def read_tree():
    with open(APP_PATH, encoding="utf-8") as fh:
        return ast.parse(fh.read())


def main_program_nodes():
    """Return the nodes of app.py that are not inside any function."""
    tree = read_tree()
    inside = {id(node) for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) for node in ast.walk(n)}
    return [node for node in ast.walk(tree) if id(node) not in inside]


def assert_returns(result, expected, call):
    assert result is not None, f"{call} returned None. Did you forget the return statement?"
    assert result == pytest.approx(expected), f"{call} should return {expected!r}, but it returned {result!r}"


@pytest.mark.it("The program should print the same four lines as before")
def test_same_output(capsys):
    load_app()
    lines = [line.strip() for line in capsys.readouterr().out.splitlines() if line.strip()]
    assert lines == EXPECTED_OUTPUT, f"The output changed. It should be {EXPECTED_OUTPUT}, but it is {lines}"


@pytest.mark.it("order_total(2) should use the default price and fee and return 21.5")
def test_defaults():
    assert_returns(get_function()(2), 21.5, "order_total(2)")


@pytest.mark.it("order_total(3, price=6) should return 19.5")
def test_custom_price():
    assert_returns(get_function()(3, price=6), 19.5, "order_total(3, price=6)")


@pytest.mark.it("order_total(4, fee=0) should return 40")
def test_custom_fee():
    assert_returns(get_function()(4, fee=0), 40, "order_total(4, fee=0)")


@pytest.mark.it("order_total(1, 8, 2) should return 10")
def test_all_arguments():
    assert_returns(get_function()(1, 8, 2), 10, "order_total(1, 8, 2)")


@pytest.mark.it("The program should use order_total instead of repeating the calculation")
def test_no_duplicated_calculation():
    tree = read_tree()
    definitions = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "order_total"]
    assert definitions, "Define a function called order_total in app.py"
    inside = {id(node) for definition in definitions for node in ast.walk(definition)}
    outside = [node for node in ast.walk(tree) if id(node) not in inside]
    calls = [n for n in outside if isinstance(n, ast.Call) and getattr(n.func, "id", None) == "order_total"]
    assert calls, "Call order_total to calculate the orders"
    repeated = [n.lineno for n in main_program_nodes() if isinstance(n, (ast.BinOp, ast.AugAssign)) and isinstance(n.op, ast.Mult)]
    assert not repeated, f"There is still a calculation outside order_total, in line {repeated and repeated[0]}"


@pytest.mark.it("You should use at least one argument by name")
def test_uses_named_arguments():
    names = {k.arg for n in ast.walk(read_tree()) if isinstance(n, ast.Call) for k in n.keywords}
    assert names & {"price", "fee"}, "Write the name of the argument when you change it, for example fee=0"
