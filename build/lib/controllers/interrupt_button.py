import time
from threading import Thread
from typing import Callable

import RPi.GPIO as GPIO

from controllers.button import Button
from controllers.c import C


class InterruptButton(Button):
    """
    A class to represent a hardware button using RPi.GPIO with interrupt-driven event detection.
    This implementation handles debouncing manually to overcome limitations in certain GPIO libraries (like lgpio).
    """

    def __init__(self, pin: int, pull_up_down: int = C.PULL_UP,
                 callback: Callable[[Button], None] = lambda channel: None,
                 bounce_time: int = 200, **kwargs):
        """
        Initializes the interrupt-driven button.

        :param pin: The GPIO pin number.
        :param pull_up_down: GPIO pull-up/down configuration (default is GPIO.PUD_UP).
        :param callback: The function to call when the button is pressed.
        :param bounce_time: Software debouncing time in milliseconds.
        :param kwargs: Additional attributes to set on the InterruptButton instance.
        """
        super().__init__(pin, pull_up_down, callback, bounce_time, **kwargs)
        # Setup GPIO in a background thread to ensure it doesn't block initialization
        Thread(target=self.__runnable, daemon=True).start()

    def __runnable(self):
        """
        Internal method to configure GPIO and add event detection.
        Runs in a background thread.
        """
        GPIO.setup(self._pin, C.IN, pull_up_down=self._pull_up_down)
        falling_rising = GPIO.FALLING if self._pull_up_down == GPIO.PUD_UP else GPIO.RISING
        # In this implementation of lgpio bounce time doesn't work. We will handle this in the __click method.
        GPIO.add_event_detect(self._pin, falling_rising, callback=self.__click, bouncetime=self._bounce_time)

    def __click(self, channel):
        """
        Internal callback triggered by GPIO interrupts. Handles manual debouncing.

        :param channel: The GPIO channel that triggered the event.
        """
        time_now: float = time.time() * 1000
        if time_now - self._last_time > self._bounce_time:
            self._last_time = time_now
            self._callback(self)

    def remove_listener(self):
        """
        Removes the event detection for the button's GPIO pin.
        """
        GPIO.remove_event_detect(self._pin)

    def virtual_click(self):
        """
        Manually triggers the button's callback function.
        """
        self._callback(self)
