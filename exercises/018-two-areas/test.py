import ast
import importlib.util
import os
import sys

import pytest

FOLDER = os.path.dirname(os.path.abspath(__file__))
MODULES = ["circle", "rectangle"]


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


@pytest.mark.it("The program should print 28.27 and 20")
def test_output(capsys):
    load("app.py")
    lines = printed_lines(capsys)
    assert lines == ["28.27", "20"], f"The program should print 28.27 and 20, but it printed {lines}"


@pytest.mark.it("You should import both modules and give them another name with as")
def test_imports_with_as():
    renamed = set()
    for node in ast.walk(read_tree("app.py")):
        if isinstance(node, ast.Import):
            renamed |= {alias.name for alias in node.names if alias.asname}
        if isinstance(node, ast.ImportFrom):
            renamed |= {node.module for alias in node.names if alias.asname}
    for name in MODULES:
        assert name in renamed, f"Import the module {name} with as, for example: import {name} as {name[0]}"


@pytest.mark.it("circle.py and rectangle.py should keep their area functions")
def test_modules_unchanged():
    assert load("circle.py").area(1) == 3.14, "Don't change circle.py"
    assert load("rectangle.py").area(2, 3) == 6, "Don't change rectangle.py"


@pytest.mark.it("The program should use the functions of the modules")
def test_no_functions_in_app():
    functions = [n.name for n in ast.walk(read_tree("app.py")) if isinstance(n, ast.FunctionDef)]
    assert not functions, "Use the functions of the modules. Don't write new ones in app.py"
