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


EXPECTED_OUTPUT = [
    "--- Ana ---", "Items: 3", "Subtotal: $120.00", "Discount: $12.00", "Total: $108.00",
    "--- Luis ---", "Items: 2", "Subtotal: $45.50", "Discount: $0.00", "Total: $45.50",
    "Grand total: $153.50",
]


@pytest.mark.it("The program should print the same result as before")
def test_same_output(capsys):
    load_app()
    lines = printed_lines(capsys)
    assert lines == EXPECTED_OUTPUT, f"The output changed. It should be {EXPECTED_OUTPUT}, but it is {lines}"


@pytest.mark.it("calculate_order(200) should return 20.0 and 180.0")
def test_with_discount():
    assert_returns(get_function("calculate_order")(200), (20.0, 180.0), "calculate_order(200)")


@pytest.mark.it("calculate_order(100) should return 0 and 100")
def test_limit():
    assert_returns(get_function("calculate_order")(100), (0, 100), "calculate_order(100)")


@pytest.mark.it("calculate_order should not print anything")
def test_calculate_does_not_print(capsys):
    calculate_order = get_function("calculate_order")
    capsys.readouterr()
    calculate_order(200)
    assert printed_lines(capsys) == [], "calculate_order should only calculate. Print in print_receipt"


@pytest.mark.it("print_receipt should print the five lines of a receipt")
def test_print_receipt(capsys):
    print_receipt = get_function("print_receipt")
    capsys.readouterr()
    print_receipt("Eva", 4, 200, 20, 180)
    lines = printed_lines(capsys)
    expected = ["--- Eva ---", "Items: 4", "Subtotal: $200.00", "Discount: $20.00", "Total: $180.00"]
    assert lines == expected, f"The receipt should be {expected}, but it is {lines}"


@pytest.mark.it("The program should use both functions instead of repeating the steps")
def test_no_duplicated_steps():
    outside = nodes_outside("calculate_order")
    assert calls_to(outside, "calculate_order"), "Call calculate_order to get the discount and the total"
    assert calls_to(nodes_outside("print_receipt"), "print_receipt"), "Call print_receipt to print each receipt"
    repeated = [n.lineno for n in main_program_nodes() if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mult)]
    assert not repeated, f"There is still a discount calculated outside calculate_order, in line {repeated and repeated[0]}"
    texts = [n.value for n in ast.walk(read_tree()) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    assert len([text for text in texts if text.startswith("Subtotal")]) == 1, "Write the lines of the receipt only once, in print_receipt"
