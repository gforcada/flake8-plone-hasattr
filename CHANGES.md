# Changelog

## 1.3.1 (unreleased)


- Detect direct `hasattr` calls using the AST, avoiding comments and strings
  and covering multiline and multiple calls.


## 1.3.0 (2026-11-01)

- update supported python versions (3.11 to 3.15) @gforcada

- improve CI speed by using `uvx` and `prek` @gforcada

- tighten GHA with `zizmor` @gforcada

## 1.2.0 (2025-10-25)

- drop python 3.8 and add python 3.13 @gforcada

- drop python 3.9 support and add Python 3.14 support @gforcada

- bump pypy minimum version to 3.10.

## 1.1.1 (2023-11-03)

- drop python 3.7 support @gforcada

- test against python 3.12 @gforcada

- use `pyproject.toml` rather than `setup.py` @gforcada

- switch from `setuptools` to `hatchling` @gforcada

- switch to `main` branch @gforcada

- use `tox` and `pre-commit` to ease project maintenance @gforcada

## 1.0.0 (2022-10-09)

- pin dependencies @gforcada

- test/QA with GitHub actions @gforcada

- overhaul testing @gforcada

## 0.2.post0 (2017-05-31)

- release universal wheels @gforcada

## 0.2 (2017-05-31)

- Added support for sublimetext (stdin/filename handling) @iham

## 0.1 (2015-09-15)

- initial release @gforcada

- create the `flake8` plugin per se @gforcada
