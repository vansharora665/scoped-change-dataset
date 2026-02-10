import copy
import pytest

from baseline import scoped_changes


def test_basic_added_file():
    before = ["src/a.py", "src/b.py"]
    after = ["src/a.py", "src/b.py", "src/c.py"]
    ignore = []

    result = scoped_changes(before, after, ignore)

    assert result == ["src/c.py"]


def test_ignored_prefix_excludes_files():
    before = ["src/a.py"]
    after = ["src/a.py", "docs/readme.md"]
    ignore = ["docs/"]

    result = scoped_changes(before, after, ignore)

    assert result == []


def test_multiple_ignore_prefixes_and_nested_paths():
    before = []
    after = [
        "docs/a.md",
        "src/utils/helpers.py",
        "src/main.py",
    ]
    ignore = ["docs/", "src/utils/"]

    result = scoped_changes(before, after, ignore)

    assert result == ["src/main.py"]


def test_duplicates_and_order_independence():
    before = ["src/a.py"]
    after = ["src/b.py", "src/a.py", "src/b.py"]
    ignore = []

    result = scoped_changes(before, after, ignore)

    assert result == ["src/b.py"]


def test_prefix_not_substring():
    before = []
    after = ["src/docs_tool.py"]
    ignore = ["docs/"]

    result = scoped_changes(before, after, ignore)

    assert result == ["src/docs_tool.py"]


def test_empty_inputs():
    before = []
    after = []
    ignore = ["src/"]

    result = scoped_changes(before, after, ignore)

    assert result == []


def test_output_is_sorted():
    before = []
    after = ["src/b.py", "src/a.py"]
    ignore = []

    result = scoped_changes(before, after, ignore)

    assert result == ["src/a.py", "src/b.py"]


def test_inputs_are_not_mutated():
    before = ["src/a.py"]
    after = ["src/a.py", "src/b.py"]
    ignore = ["docs/"]

    before_copy = copy.deepcopy(before)
    after_copy = copy.deepcopy(after)
    ignore_copy = copy.deepcopy(ignore)

    scoped_changes(before, after, ignore)

    assert before == before_copy
    assert after == after_copy
    assert ignore == ignore_copy
