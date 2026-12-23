import ast
import importlib.util
import os
import subprocess
import sys

import pytest

FOLDER = os.path.dirname(os.path.abspath(__file__))
MODULES = ["greetings"]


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


@pytest.mark.it("app.py should print only Hello, Ana!")
def test_app_output(capsys):
    load("app.py")
    lines = printed_lines(capsys)
    assert lines == ["Hello, Ana!"], f"app.py should print only 'Hello, Ana!', but it printed {lines}"


@pytest.mark.it("greetings.py should not print anything when it is imported")
def test_module_is_silent(capsys):
    module = load("greetings.py")
    assert printed_lines(capsys) == [], "Put the test lines of greetings.py inside the if block"
    assert callable(getattr(module, "greet", None)), "Keep the function greet outside the if block"
    assert module.greet("Leo") == "Hello, Leo!", "greet('Leo') should return 'Hello, Leo!'"


@pytest.mark.it("greetings.py should print its test lines when it is executed directly")
def test_module_executed_directly():
    result = subprocess.run([sys.executable, os.path.join(FOLDER, "greetings.py")], stdout=subprocess.PIPE, universal_newlines=True)
    lines = [line.strip() for line in result.stdout.splitlines() if line.strip()]
    assert lines == ["Trying greet...", "Hello, Test!"], f"Don't delete the test lines. greetings.py printed {lines}"


@pytest.mark.it("app.py should still import greet from greetings.py")
def test_app_imports_module():
    tree = read_tree("app.py")
    names = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    names |= {alias.name for n in ast.walk(tree) if isinstance(n, ast.Import) for alias in n.names}
    assert "greetings" in names, "Keep the import of greetings in app.py"
