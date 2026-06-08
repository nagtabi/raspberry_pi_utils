import time
from abc import ABC, abstractmethod
from typing import Callable

from controllers.c import C


# IMPORTANT YOU MUST HAVE INSTALLED THE lgpio and rpi-lgpio packages to the system-wide python and
# create virtual environment with: python3 -m venv --system-site-packages .venv

class Button(ABC):
    """
    Abstract base class for all button types (interrupt-based or polled).
    Provides common properties and initialization for GPIO pin configuration and debouncing.
    """

    def __init__(self, pin: int, pull_up_down: int = C.PULL_UP,
                 callback: Callable[["Button"], None] = lambda bt: None,
                 bounce_time: int = 200, **kwargs):
        """
        Initializes the base button attributes.

        :param pin: The GPIO pin number.
        :param pull_up_down: GPIO pull-up/down configuration (e.g., GPIO.PUD_UP or GPIO.PUD_DOWN).
        :param callback: The function to be called when a valid button press is detected.
        :param bounce_time: Debounce time in milliseconds to filter out noise.
        :param kwargs: Arbitrary keyword arguments to be set as attributes on the instance.
        """
        self._pin: int = pin
        self._pull_up_down: int = pull_up_down
        self._callback: Callable[["Button"], None] = callback
        self._bounce_time: int = bounce_time
        self._last_time: float = time.time() * 1000
        for key, value in kwargs.items():
            self.__setattr__(key, value)

    @property
    def pin(self):
        """Returns the GPIO pin number associated with this button."""
        return self._pin

    @property
    def last_time_clicked(self):
        """Returns the timestamp (in ms) of the last detected valid click."""
        return self._last_time

    @property
    def bounce_time(self):
        """Returns the configured debounce time in milliseconds."""
        return self._bounce_time

    @abstractmethod
    def virtual_click(self):
        """
        Abstract method to simulate a button click programmatically.
        Must be implemented by subclasses.
        """
        pass
