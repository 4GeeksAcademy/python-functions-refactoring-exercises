import ast
import importlib.util
import os
import sys

import pytest

FOLDER = os.path.dirname(os.path.abspath(__file__))
MODULES = ["customers", "orders", "formatting"]


def load(filename):
    """Load a student file as a fresh module, so it can import the files next to it."""
    for name in MODULES:
        sys.modules.pop(name, None)
    if FOLDER not in sys.path:
        sys.path.insert(0, FOLDER)
    spec = importlib.util.spec_from_file_location(filename[:-3], os.path.join(FOLDER, filename))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_tree(filename):
    with open(os.path.join(FOLDER, filename), encoding="utf-8") as fh:
        return ast.parse(fh.read())


def printed_lines(capsys):
    return [line.strip() for line in capsys.readouterr().out.splitlines() if line.strip()]


def defined_functions(filename):
    return [n.name for n in ast.walk(read_tree(filename)) if isinstance(n, ast.FunctionDef)]


def imported_modules(filename):
    tree = read_tree(filename)
    names = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    return names | {alias.name for n in ast.walk(tree) if isinstance(n, ast.Import) for alias in n.names}


@pytest.mark.it("The program should run without errors and print the two lines")
def test_output(capsys):
    try:
        load("app.py")
    except ImportError as error:
        pytest.fail(f"There is still a problem with the imports: {error}")
    lines = printed_lines(capsys)
    expected = ["Customer: Ana owes $15.50", "Customer: Luis - $20.00"]
    assert lines == expected, f"The program should print {expected}, but it printed {lines}"


@pytest.mark.it("format_price should be only in formatting.py")
def test_function_moved():
    assert "format_price" in defined_functions("formatting.py"), "Move format_price to formatting.py"
    for filename in ["app.py", "customers.py", "orders.py"]:
        assert "format_price" not in defined_functions(filename), f"format_price should not be in {filename} anymore"


@pytest.mark.it("formatting.py should not import the other modules")
def test_formatting_is_independent():
    assert not imported_modules("formatting.py") & {"customers", "orders"}, "formatting.py should not import customers or orders"


@pytest.mark.it("customers.py and orders.py should not import each other")
def test_no_circle():
    circle = "orders" in imported_modules("customers.py") and "customers" in imported_modules("orders.py")
    assert not circle, "customers.py should import format_price from formatting.py, not from orders.py"


@pytest.mark.it("The other functions should stay in their modules")
def test_other_functions():
    for filename, names in [("customers.py", ["customer_label", "customer_balance"]), ("orders.py", ["order_summary"])]:
        for name in names:
            assert name in defined_functions(filename), f"Keep the function {name} in {filename}"
