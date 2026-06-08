from collections.abc import Callable
from threading import Thread
from typing import Any


class _Background:
    """
    A helper class to execute a callback function in a separate daemon thread.
    """
    def __init__(self, callback: Callable[[Any], None], *args, **kwargs):
        """
        Initializes the background execution wrapper.

        :param callback: The function to be executed.
        :param args: Positional arguments for the callback.
        :param kwargs: Keyword arguments for the callback.
        """
        self.callback = callback
        self.args = args
        self.kwargs = kwargs

    def start(self):
        """
        Starts the callback in a new daemon thread.
        """
        Thread(target=self.callback, args=self.args, kwargs=self.kwargs, daemon=True).start()
