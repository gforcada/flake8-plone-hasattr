from flake8_plone_hasattr import PloneHasattrChecker

import ast
import pytest
import subprocess
import sys
import textwrap


def checker_for(source):
    source = textwrap.dedent(source)
    return PloneHasattrChecker(ast.parse(source), source.splitlines(True))


def check_code(source, expected_codes=None):
    """Check if the given source code generates the given flake8 errors

    If `expected_codes` is a string is converted to a list,
    if it is not given, then it is expected to **not** generate any error.
    """
    if isinstance(expected_codes, str):
        expected_codes = [expected_codes]
    elif expected_codes is None:
        expected_codes = []

    checker = checker_for(source)
    return_values = list(checker.run())

    assert len(return_values) == len(expected_codes)
    for item, code in zip(return_values, expected_codes):
        assert item[2].startswith(f'{code} ')


def test_all_good():
    source = 'import os'
    check_code(source)


def test_error():
    source = 'hasattr("foo")'
    check_code(source, 'P002')


def test_line():
    source = """
    a = 3
    hasattr(a, "max")
    """
    checker = checker_for(source)
    return_values = list(checker.run())

    assert return_values[0][0] == 3


def test_column():
    source = """
    class MyObject:
        def my_function(self):
            hasattr(a, "max")
    """
    checker = checker_for(source)
    return_values = list(checker.run())

    assert return_values[0][1] == 8


def test_stdin():
    source = 'a = 3\nhasattr(a, "max")\n'
    result = subprocess.run(
        [sys.executable, '-m', 'flake8', '--isolated', '--select=P002', '-'],
        input=source,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 1
    assert result.stdout.count('P002') == 1
    assert result.stderr == ''


@pytest.mark.parametrize(
    ('source', 'expected'),
    [
        ('# hasattr(obj, "thing")\n', []),
        ('text = "call hasattr(obj, thing)"\n', []),
        ('def hasattr(obj, name):\n    pass\n', []),
        ('obj.hasattr("thing")\n', []),
        ('hasattr\n', []),
        ('if hasattr (obj, "thing"):\n    pass\n', ['1:4']),
        ('hasattr(\n    obj,\n    "thing",\n)\n', ['1:1']),
        ('result = (hasattr(obj, "thing"))\n', ['1:11']),
        ('hasattr(a, "a"); hasattr(b, "b")\n', ['1:1', '1:18']),
        ('é = 1; hasattr(obj, "thing")\n', ['1:8']),
        ('hasattr(obj, "thing")  # noqa: P002\n', []),
    ],
)
def test_flake8_stdin_locations(source, expected):
    result = subprocess.run(
        [
            sys.executable,
            '-m',
            'flake8',
            '--isolated',
            '--select=P002',
            '--format=%(row)d:%(col)d',
            '-',
        ],
        input=source,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.stderr == ''
    assert result.returncode == bool(expected)
    assert result.stdout.splitlines() == expected


def test_flake8_non_utf8_file(tmp_path):
    path = tmp_path / 'latin1.py'
    path.write_bytes(
        '# coding: latin-1\né = 1; hasattr(obj, "thing")\n'.encode('latin-1')
    )
    result = subprocess.run(
        [
            sys.executable,
            '-m',
            'flake8',
            '--isolated',
            '--select=P002',
            '--format=%(row)d:%(col)d',
            str(path),
        ],
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.stderr == ''
    assert result.returncode == 1
    assert result.stdout.splitlines() == ['2:8']
