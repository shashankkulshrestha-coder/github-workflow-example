from app import add, multiply

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

"""
`assert` checks whether an expression is `True`.

- `assert add(2, 3) == 5` means: call `add(2, 3)`, and raise an error if the result is not `5`.
- If the expression is `True`, the test continues.
- If it is `False`, Python raises an `AssertionError`.

For example:

```python
def test_add():
    assert add(2, 3) == 5
```

Here, `add(2, 3) == 5` is an expected condition. If `add` returns `5`, the test passes; otherwise, it fails.

Create a python virtual environment and install pytest:

```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\\Scripts\\activate`
python3 -m venv test-env
source test-env/bin/activate
pip install pytest
```
"""
