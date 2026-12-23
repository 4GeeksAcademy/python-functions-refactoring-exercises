import ast
import importlib.util
import os
import sys

import pytest

FOLDER = os.path.dirname(os.path.abspath(__file__))
FUNCTIONS = ["add_tax", "format_price"]


def load(filename):
    """Load a student file as a fresh module, so it can import the files next to it."""
    sys.modules.pop("prices", None)
    if FOLDER not in sys.path:
        sys.path.insert(0, FOLDER)
    spec = importlib.util.spec_from_file_location("student_file", os.path.join(FOLDER, filename))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_tree(filename):
    with open(os.path.join(FOLDER, filename), encoding="utf-8") as fh:
        return ast.parse(fh.read())


def defined_functions(filename):
    return [n.name for n in ast.walk(read_tree(filename)) if isinstance(n, ast.FunctionDef)]


@pytest.mark.it("The program should print the same result as before")
def test_same_output(capsys):
    load("app.py")
    lines = [line.strip() for line in capsys.readouterr().out.splitlines() if line.strip()]
    assert lines == ["$121.00", "$60.50"], f"app.py should print $121.00 and $60.50, but it printed {lines}"


@pytest.mark.it("add_tax and format_price should be in prices.py")
def test_functions_in_module():
    for name in FUNCTIONS:
        assert name in defined_functions("prices.py"), f"Move the function {name} to prices.py"


@pytest.mark.it("add_tax and format_price should work when they are imported")
def test_functions_work():
    prices = load("prices.py")
    for name in FUNCTIONS:
        assert callable(getattr(prices, name, None)), f"Move the function {name} to prices.py"
    assert prices.add_tax(200) == pytest.approx(242), "add_tax(200) should return 242.0"
    assert prices.format_price(3) == "$3.00", "format_price(3) should return '$3.00'"


@pytest.mark.it("app.py should not define the functions anymore")
def test_functions_not_in_app():
    for name in FUNCTIONS:
        assert name not in defined_functions("app.py"), f"{name} is still in app.py. Move it, don't copy it"


@pytest.mark.it("app.py should import the functions with from prices import ...")
def test_app_imports_module():
    imports = [n for n in ast.walk(read_tree("app.py")) if isinstance(n, ast.ImportFrom) and n.module == "prices"]
    assert imports, "Write from prices import ... at the top of app.py"


@pytest.mark.it("The print() lines should stay in app.py")
def test_module_does_not_print(capsys):
    load("prices.py")
    assert capsys.readouterr().out == "", "Leave the print() lines in app.py, not in prices.py"
