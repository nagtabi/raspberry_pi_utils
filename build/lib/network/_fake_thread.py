from typing import Callable, Any


class _FakeThread:
    """
    A helper class that mimics the interface of a Thread but executes the callback synchronously 
    in the current thread. Used for toggleable foreground/background execution strategies.
    """
    def __init__(self, callback: Callable[[Any], None], *args, **kwargs):
        """
        Initializes the synchronous execution wrapper.

        :param callback: The function to be executed.
        :param args: Positional arguments for the callback.
        :param kwargs: Keyword arguments for the callback.
        """
        self.callback = callback
        self.args = args
        self.kwargs = kwargs

    def start(self):
        """
        Executes the callback immediately in the caller's thread.
        """
        self.callback(*self.args, **self.kwargs)
