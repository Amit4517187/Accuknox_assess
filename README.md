# AccuKnox Django trainee assignment

Run these commands from the directory containing manage.py with Python 3.10 or later.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py test exercises -v 2
```

## Django signals

The runnable examples are in `exercises/tests.py`. They use ordinary synchronous receivers.

1. **Does the caller wait?** Yes. The first test records the order of execution and checks that `Signal.send()` returns the receiver’s completed result.
2. **Which thread runs the receiver?** With `send()` and a synchronous receiver, the caller and receiver run on the same thread. The second test reads the thread ID inside each and checks that they match. Django also supports async receivers and `asend()`, which use different dispatch paths.
3. **Do the writes share a transaction?** Yes, when the caller has an active transaction and the receiver writes through the same database connection. The third test saves an entry inside `atomic()`. Its `post_save` receiver inserts a second entry. The test checks that both exist, rolls back the caller’s transaction, then checks that both are gone. In autocommit mode, dispatching a signal does not open a shared transaction.

## Rectangle

The class in `exercises/rectangle.py` accepts two integers. Each iteration yields the length first and the width second.

```python
from exercises.rectangle import Rectangle

assert list(Rectangle(8, 3)) == [{"length": 8}, {"width": 3}]
```
