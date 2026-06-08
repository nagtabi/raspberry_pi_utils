"""
This script serves as a comprehensive test and demonstration file for various
functionalities provided by the RaspbyUtils library. It showcases the usage of:
- Interrupt-driven buttons (`InterruptButton`)
- Output pins (`OutPin`) with basic on/off control and Pulse Width Modulation (PWM)
- Timers (`Timer`) for scheduled tasks
- Program flow control (`ProgramFlowControl`) for managing the application lifecycle

It includes examples of button callbacks, LED fading using PWM, and structured program execution.
"""
import RPi.GPIO as GPIO
from timer import Timer # Assuming 'timer' is a module in the project or a dependency

from controllers import gpio_cleanup # Assuming gpio_cleanup is a function in controllers/__init__.py
from controllers.button import Button # This import seems to be for type hinting, as InterruptButton is used
from controllers.c import C
from controllers.interrupt_button import InterruptButton
from controllers.out_pin import OutPin
from controllers.pol_button_handler import PollButtonHandler # Imported but commented out usage
from system.program_flow_control import ProgramFlowControl


def button_callback(bt: Button):
    """
    A generic callback function for button presses.
    Prints information about the button that triggered the callback.

    :param bt: The button instance that triggered the callback.
    """
    print(f"Here we go poll button: {bt.last_time_clicked}, {bt.name}")


def bt_callback_factory():
    """
    A factory function to create button callback functions with state (e.g., a counter).
    Each returned callback maintains its own count for the button it's assigned to.
    """
    # count = 0 # Example of a local counter, now moved to button instance
    def wrapper(source: Button):
        # nonlocal count
        # count += 1
        source.count += 1 # Assumes the button object has a 'count' attribute
        print(f"name: {source.name}, count: {source.count}")

    return wrapper


def bt_toggle_led_on_off(out: OutPin):
    """
    Callback function to toggle the state of an OutPin (e.g., an LED).

    :param out: The OutPin instance to toggle.
    """
    out.change_state()


def fading_led_factory(out_p: OutPin, duty_c: int = 0):
    """
    A factory function that creates a callback for fading an LED using PWM.
    The returned callback will gradually increase and decrease the LED's brightness.

    :param out_p: The OutPin instance connected to the LED.
    :param duty_c: Initial duty cycle for the PWM.
    :return: A callable function that, when executed, adjusts the LED's duty cycle.
    """
    increase = 2
    multiplier = {0: -1, 100: -1} # Used to reverse direction at min/max brightness

    def wrapper():
        nonlocal increase, duty_c
        duty_c += increase
        # Reverse direction if min (0) or max (100) duty cycle is reached
        increase *= multiplier.get(duty_c, 1)
        # print(f"Duty cycle: {duty_c}, increase: {increase}") # Debug print
        out_p.change_duty_cycle(duty_c)

    return wrapper


# --- Main execution block ---

# Set the GPIO numbering mode to BCM (Broadcom SOC channel numbering)
GPIO.setmode(GPIO.BCM)

# Initialize an output pin for an LED (e.g., on GPIO 12)
out_pin = OutPin(12, C.OFF, name="LED pin")

# Initialize an interrupt-driven button on GPIO 21.
# When pressed, it will toggle the state of 'out_pin'.
# 'count' is an example of adding custom attributes to the button instance.
button = InterruptButton(pin=21, callback=lambda bt: bt_toggle_led_on_off(out_pin),
                         pull_up_down=C.PULL_DOWN, bounce_time=200,
                         name="Interrupt test", count=0)

# Initialize the ProgramFlowControl singleton for managing the main program loop.
control = ProgramFlowControl()

# --- Polling Button Handler (currently commented out) ---
# poll_button = PollButton(pin=21, callback=button_callback, pull_up_down=GPIO.PUD_DOWN, bounce_time=200,
#                          name="Poll test button")
# PollButtonHandler.add_button(poll_button)
# PollButtonHandler.start_listening()

# Start PWM on the output pin with initial settings.
# The return value 'volt' seems to be a calculated value based on duty cycle.
volt = out_pin.pulse_with_modulation(100, 100) # Frequency 100Hz, Duty Cycle 100%
print(f"PWM: {volt}")


def timer_callback():
    """
    An empty callback for the Timer, can be replaced with actual logic.
    """
    pass

# Initialize a Timer to repeatedly call the fading LED function.
# This creates a smooth fading effect for the LED connected to 'out_pin'.
timer = Timer(tick=0.012, repeat=True, callback=fading_led_factory(out_p=out_pin), daemon=True)
timer.start()

# --- Menu System (currently commented out) ---
# menu = Menu()
# menu.add_menu_item("p", lambda: print("hello menu"), "Print text")
# menu.add_menu_item("v", bt_callback_factory(), "Button callback", source=button)
# menu.add_menu_item("x", lambda: True, "Exit")
# sub_menu = Menu()
# sub_menu.add_menu_item("v", lambda: print("hello sub menu"), "Print text")
# sub_menu.add_menu_item("x", lambda: True, "Exit submenu")
# menu.add_menu_item("s", sub_menu.show_menu, "Show sub menu")
# menu.show_menu()

print("Exit: Ctrl + C")

# Keep the main program running indefinitely, waiting for a KeyboardInterrupt.
# This allows background threads (like the button listener and timer) to operate.
# control.main_loop(lambda: print("Background loop"), step_sleep_time=1, clean_up=lambda: print("Clean up"))
control.wait()
print("End of program")

# --- Cleanup ---
# Stop the polling button handler if it was started.
PollButtonHandler.stop_listening()
# Stop PWM on the output pin.
out_pin.stop_pulse_with_modulation()
# Stop the timer thread.
timer.stop_immediately()
# Clean up all RPi.GPIO resources.
gpio_cleanup()
