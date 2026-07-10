import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

from exercise import (
    parse_requirements,
    pin_versions,
    resolve_import_style,
    add_to_search_path,
)


def test_parse_requirements_basic():
    text = "requests==2.31.0\nnumpy==1.26.0\n"
    assert parse_requirements(text) == [
        ("requests", "2.31.0"),
        ("numpy", "1.26.0"),
    ]


def test_parse_requirements_ignores_blank_lines():
    text = "requests==2.31.0\n\n\nnumpy==1.26.0\n"
    assert parse_requirements(text) == [
        ("requests", "2.31.0"),
        ("numpy", "1.26.0"),
    ]


def test_pin_versions():
    packages = {"requests": "2.31.0", "numpy": "1.26.0"}
    assert pin_versions(packages) == "requests==2.31.0\nnumpy==1.26.0\n"


def test_pin_versions_roundtrip():
    packages = {"pandas": "2.1.1"}
    text = pin_versions(packages)
    assert parse_requirements(text) == [("pandas", "2.1.1")]


def test_resolve_import_style():
    assert resolve_import_style("import module") == "full module import"
    assert (
        resolve_import_style("from module import X")
        == "direct import of a specific name"
    )
    assert resolve_import_style("import module as m") == "aliased import"
    assert (
        resolve_import_style("from . import X")
        == "relative import from the same package"
    )
    assert resolve_import_style("garbage") == "unknown import style"


def test_add_to_search_path_inserts_first():
    paths = ["", "/usr/lib/python3.12"]
    result = add_to_search_path(paths, "/my/libs")
    assert result == ["/my/libs", "", "/usr/lib/python3.12"]


def test_add_to_search_path_no_duplicate():
    paths = ["/my/libs", ""]
    result = add_to_search_path(paths, "/my/libs")
    assert result == ["/my/libs", ""]


def test_add_to_search_path_does_not_mutate_original():
    paths = ["", "/usr/lib"]
    add_to_search_path(paths, "/my/libs")
    assert paths == ["", "/usr/lib"]
