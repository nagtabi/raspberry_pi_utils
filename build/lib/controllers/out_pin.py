from threading import Thread

import RPi.GPIO as GPIO

from controllers.c import C


class OutPin:
    """
    A class to represent and control a GPIO output pin.
    Supports basic on/off states and Pulse Width Modulation (PWM).
    """

    def __init__(self, pin: int, start_state: int = C.OFF, **kwargs):
        """
        Initializes the output pin.

        :param pin: The GPIO pin number.
        :param start_state: The initial state of the pin (C.ON or C.OFF).
        :param kwargs: Additional attributes to set on the OutPin instance.
        """
        self.__pin = pin
        self.__state = start_state
        # Pin setup is offloaded to a background thread to prevent initialization lag
        Thread(target=self.__init_pin, args=(start_state,), daemon=True).start()
        self.__pwm = None
        for key, value in kwargs.items():
            self.__setattr__(key, value)

    def __init_pin(self, start_state: int):
        """
        Internal method to configure the GPIO pin as an output and set its initial state.
        """
        GPIO.setup(self.__pin, GPIO.OUT)
        GPIO.output(self.__pin, start_state)

    @property
    def pin(self) -> int:
        """Returns the GPIO pin number."""
        return self.__pin

    @property
    def is_on(self) -> bool:
        """Returns True if the pin state is currently ON."""
        return self.__state == C.ON

    @property
    def is_off(self) -> bool:
        """Returns True if the pin state is currently OFF."""
        return self.__state == C.OFF

    def turn_on(self):
        """Sets the pin state to ON."""
        GPIO.output(self.__pin, C.ON)
        self.__state = C.ON

    def turn_off(self):
        """Sets the pin state to OFF."""
        GPIO.output(self.__pin, C.OFF)
        self.__state = C.OFF

    def change_state(self):
        """Toggles the pin state between ON and OFF."""
        if self.__state == C.ON:
            self.turn_off()
        else:
            self.turn_on()

    def pulse_with_modulation(self, frequency: int, duty_cycle: int) -> float:
        """
        Starts Pulse Width Modulation (PWM) on the pin.

        :param frequency: The frequency of the PWM signal in Hz.
        :param duty_cycle: The duty cycle percentage (0-100).
        :return: A calculated value related to the duty cycle (likely for timing/scaling).
        """
        duty_cycle %= 101
        self.__pwm = GPIO.PWM(self.__pin, frequency)
        self.__pwm.start(duty_cycle)
        return 0.033 * duty_cycle

    def stop_pulse_with_modulation(self):
        """Stops the PWM signal if it is currently running."""
        if self.__pwm:
            self.__pwm.stop()

    def change_duty_cycle(self, duty_cycle: int):
        """
        Changes the duty cycle of an active PWM signal.

        :param duty_cycle: The new duty cycle percentage (0-100).
        """
        if self.__pwm:
            duty_cycle %= 101
            self.__pwm.ChangeDutyCycle(duty_cycle)
