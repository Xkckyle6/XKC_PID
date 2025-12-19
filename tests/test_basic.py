import os
import sys

# Ensure src is on sys.path for importing the package during tests
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from my_project.main import run


def test_run_returns_expected_string():
    assert run() == "Hello from my_project"
