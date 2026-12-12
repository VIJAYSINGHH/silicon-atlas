"""Initial package smoke tests for SILICON ATLAS."""

from importlib import import_module


def test_package_import():
    package = import_module("silicon_atlas")
    assert package.__name__ == "silicon_atlas"


def test_package_documentation():
    package = import_module("silicon_atlas")
    assert package.__doc__
