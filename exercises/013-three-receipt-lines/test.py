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


EXPECTED_OUTPUT = ["Coffee: 2 x $2.50 = $5.00", "Bread: 3 x $1.20 = $3.60", "Juice: 1 x $3.00 = $3.00"]


@pytest.mark.it("The program should print the same receipt as before")
def test_same_output(capsys):
    load_app()
    lines = printed_lines(capsys)
    assert lines == EXPECTED_OUTPUT, f"The output changed. It should be {EXPECTED_OUTPUT}, but it is {lines}"


@pytest.mark.it('receipt_line("Tea", 2, 1) should return the text of the line')
def test_returns_text():
    result = get_function("receipt_line")("Tea", 2, 1)
    assert result is not None, "receipt_line returned None. Return the text instead of printing it"
    assert result == "Tea: 1 x $2.00 = $2.00", f"receipt_line('Tea', 2, 1) returned {result!r}"


@pytest.mark.it("The three blocks should be replaced with calls to receipt_line")
def test_no_duplicated_blocks():
    outside = nodes_outside("receipt_line")
    assert calls_to(outside, "receipt_line"), "Call receipt_line to create the lines"
    repeated = [n.lineno for n in main_program_nodes() if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mult)]
    assert not repeated, f"There is still a calculation outside receipt_line, in line {repeated and repeated[0]}"
