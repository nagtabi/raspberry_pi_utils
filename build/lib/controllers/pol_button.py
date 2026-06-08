import time
from typing import Callable

import RPi.GPIO as GPIO

from controllers.button import Button
from controllers.c import C


class PollButton(Button):
    """
    A class representing a button designed for polled event handling.
    Unlike the interrupt-driven Button class, this relies on a handler to periodically check its state.
    """

    def __init__(self, pin: int, pull_up_down: int = C.PULL_UP,
                 callback: Callable[[Button], None] = lambda bt: None,
                 bounce_time: int = 200, **kwargs):
        """
        Initializes the polling-based button.

        :param pin: The GPIO pin number.
        :param pull_up_down: GPIO pull-up/down configuration (default is GPIO.PUD_UP).
        :param callback: The function to call when a click is detected.
        :param bounce_time: Debouncing time in milliseconds.
        :param kwargs: Additional attributes to set on the PolButton instance.
        """
        super().__init__(pin, pull_up_down, callback, bounce_time, **kwargs)

        GPIO.setup(pin, GPIO.IN, pull_up_down=pull_up_down)
        self.__falling_rising: int = GPIO.LOW if pull_up_down == GPIO.PUD_UP else GPIO.HIGH
        for key, value in kwargs.items():
            self.__setattr__(key, value)

    def check_click(self):
        """
        Checks if the button is currently pressed and handles debouncing.
        """

        if GPIO.input(self._pin) == self.__falling_rising:
            time_now: float = time.time() * 1000
            if time_now - self._last_time > self._bounce_time:
                self._last_time = time_now
                self._callback(self)

    def __eq__(self, value, /):
        return isinstance(value, PollButton) and self._pin == value._pin

    def virtual_click(self):
        self._callback(self)
