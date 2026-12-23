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


def nodes_outside(name):
    """Return the nodes of app.py that are not inside the function."""
    tree = read_tree()
    definitions = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name]
    assert definitions, f"Define a function called {name} in app.py"
    inside = {id(node) for definition in definitions for node in ast.walk(definition)}
    return [node for node in ast.walk(tree) if id(node) not in inside]


def main_program_nodes():
    """Return the nodes of app.py that are not inside any function."""
    tree = read_tree()
    inside = {id(node) for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) for node in ast.walk(n)}
    return [node for node in ast.walk(tree) if id(node) not in inside]


def calls_to(nodes, name):
    return [n for n in nodes if isinstance(n, ast.Call) and getattr(n.func, "id", None) == name]


EXPECTED_OUTPUT = ["Package 1: $4", "Package 2: $7", "Package 3: $12"]


@pytest.mark.it("The program should print the same result as before")
def test_same_output(capsys):
    load_app()
    lines = printed_lines(capsys)
    assert lines == EXPECTED_OUTPUT, f"The output changed. It should be {EXPECTED_OUTPUT}, but it is {lines}"


@pytest.mark.it("shipping_cost should return 4 up to 1 kg")
def test_light():
    assert_returns(get_function("shipping_cost")(0.2), 4, "shipping_cost(0.2)")
    assert_returns(get_function("shipping_cost")(1), 4, "shipping_cost(1)")


@pytest.mark.it("shipping_cost should return 7 from more than 1 kg up to 5 kg")
def test_medium():
    assert_returns(get_function("shipping_cost")(1.1), 7, "shipping_cost(1.1)")
    assert_returns(get_function("shipping_cost")(5), 7, "shipping_cost(5)")


@pytest.mark.it("shipping_cost should return 12 above 5 kg")
def test_heavy():
    assert_returns(get_function("shipping_cost")(5.1), 12, "shipping_cost(5.1)")


@pytest.mark.it("The rule should be written only once, inside shipping_cost")
def test_no_duplicated_rule():
    outside = nodes_outside("shipping_cost")
    assert calls_to(outside, "shipping_cost"), "Call shipping_cost to calculate the costs"
    repeated = [n.lineno for n in main_program_nodes() if isinstance(n, ast.If) and "weight" in ast.dump(n.test)]
    assert not repeated, f"There is still an if block outside shipping_cost, in line {repeated and repeated[0]}"
