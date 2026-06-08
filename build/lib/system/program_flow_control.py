from collections.abc import Callable
from threading import Event, Thread
from typing import Any


# sudo apt install swig
class ProgramFlowControl:
    """
    A singleton class used to manage program execution flow using threading events.
    Useful for keeping a script running or managing looping logic until a signal or interrupt occurs.
    """
    __instance = None

    def __new__(cls, *args, **kwargs):
        if cls.__instance is None:
            cls.__instance = super(ProgramFlowControl, cls).__new__(cls)
        return cls.__instance

    def __init__(self):
        """
        Initializes the ProgramFlowControl singleton with a threading Event.
        """
        if not hasattr(self, '_initialized'):
            self.__event = Event()
            self._initialized = True

    def wait(self, time: int = None):
        """
        Blocks the current thread until the internal event is set or the timeout occurs.
        Gracefully handles KeyboardInterrupt by triggering the release signal.

        :param time: Optional timeout in seconds.
        """
        try:
            self.__event.wait(time)
        except KeyboardInterrupt:
            self.let()

    def let(self, clean_up: Callable[[Any], None] = lambda: None, *args, **kwargs):
        """
        Signals the event to unblock waiting threads and executes an optional cleanup function.

        :param clean_up: Function to call before clearing the event.
        :param args: Positional arguments for the cleanup function.
        :param kwargs: Keyword arguments for the cleanup function.
        """
        self.__event.set()
        clean_up(*args, **kwargs)
        self.__event.clear()

    def main_loop(self, callback: Callable[[], None], step_sleep_time: float = None,
                  clean_up: Callable[[], None] = lambda: None):
        """
        Executes a continuous loop in the foreground until interrupted.

        :param callback: The function to execute on each iteration.
        :param step_sleep_time: Optional time (in seconds) to wait between iterations.
        :param clean_up: Function to execute when the loop is terminated.
        """
        try:
            while not self.__event.is_set():
                callback()
                if step_sleep_time:
                    self.__event.wait(step_sleep_time)
        except KeyboardInterrupt:
            pass
        finally:
            clean_up()

    def background_loop(self, callback: Callable[[], None],
                        step_sleep_time: float = None,
                        daemon: bool = True):
        """
        Executes a continuous loop in a background thread.

        :param callback: The function to execute on each iteration.
        :param step_sleep_time: Optional time (in seconds) to wait between iterations.
        :param daemon: Whether the thread should be a daemon (exits when main thread exits).
        """
        Thread(target=self.main_loop, args=(callback, step_sleep_time), daemon=daemon).start()
