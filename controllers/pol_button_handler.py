import time
from collections.abc import Callable
from threading import Thread

from controllers.pol_button import PollButton
from exceptions.exceptions import NotInstantiableException


class PollButtonHandler:
    """
    A static utility class that manages and polls a collection of PollButton
    instances in a separate thread.
    """
    __buttons: list[PollButton] = []
    __listen = False
    __pre_check = lambda: None
    __post_check = lambda: None

    def __new__(cls, *args, **kwargs):
        raise NotInstantiableException()

    @classmethod
    def add_button(cls, button: PollButton):
        """
        Registers a button to be polled.

        :param button: The PolButton instance to add.
        """
        cls.__chek_type(button)
        if button not in cls.__buttons:
            cls.__buttons.append(button)

    @classmethod
    def remove_button(cls, button: PollButton):
        """
        Removes a button from the polling list.

        :param button: The PolButton instance to remove.
        """
        if button in cls.__buttons:
            cls.__buttons.remove(button)

    @classmethod
    def __chek_type(cls, button: PollButton):
        if not isinstance(button, PollButton):
            raise TypeError("It has to be a PollButton object!")

    @classmethod
    def __listen_for_events(cls):
        """Internal polling loop."""

        while cls.__listen:
            cls.__pre_check()
            for button in cls.__buttons:
                button.check_click()
            cls.__post_check()
            time.sleep(0.1)

    @classmethod
    def start_listening(cls, pre_check: Callable[[], None] = lambda: None,
                        post_check: Callable[[], None] = lambda: None):
        """
        Starts the background thread that polls the registered buttons.

        :param pre_check: Optional callback executed before each polling cycle.
        :param post_check: Optional callback executed after each polling cycle.
        """
        if cls.__listen:
            return
        cls.__pre_check = pre_check
        cls.__post_check = post_check
        cls.__listen = True
        Thread(target=cls.__listen_for_events, daemon=True).start()

    @classmethod
    def stop_listening(cls):
        """Stops the polling background thread."""
        cls.__listen = False
