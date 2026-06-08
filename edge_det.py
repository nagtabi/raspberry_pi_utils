#!/usr/bin/python3
"""
This script demonstrates basic RPi.GPIO event detection (interrupt-driven)
for a button press on a specified GPIO pin.
It uses a background thread to run the main logic and an Event to keep the
main program alive until a KeyboardInterrupt.
"""
import sys
from threading import Event, Thread

import RPi.GPIO as G


def cb(channel):
    """
    Callback function executed when a rising edge is detected on the GPIO pin.

    :param channel: The GPIO channel number that triggered the event.
    """
    print(f"Callback triggered on channel {channel}!")


def main():
    """
    Main function to set up GPIO, add event detection, and print status.
    """
    print(f"Python version: {sys.version}")
    print(f"RPi.GPIO version: {G.VERSION}")

    G.setmode(G.BCM)
    pin = 21

    # Configure the GPIO pin as an input with a pull-down resistor.
    # This means the pin will be LOW by default and go HIGH when a button connects it to 3.3V.
    G.setup(pin, G.IN, pull_up_down=G.PUD_DOWN)

    print(f"Initial state of pin {pin}: {G.input(pin)}")

    # Add event detection for a rising edge.
    # The 'bouncetime' parameter provides hardware debouncing.
    try:
        G.add_event_detect(pin, G.RISING, callback=cb, bouncetime=300)
        print(f"Event detect added on pin {pin}")
    except Exception as e:
        print(f"Failed to add event detect: {e}")

    print("Monitoring pin state. Press Ctrl+C to stop.")


if __name__ == "__main__":
    # Run the main setup logic in a background daemon thread.
    # This allows the main thread to wait for a KeyboardInterrupt.
    Thread(target=main, daemon=True).start()
    
    # Use a threading Event to keep the main program alive indefinitely
    # until a KeyboardInterrupt occurs.
    event = Event()
    try:
        event.wait() # Blocks indefinitely
    except KeyboardInterrupt:
        print("\nKeyboardInterrupt detected. Exiting...")
    finally:
        # Clean up all GPIO settings to release resources.
        G.cleanup()
        print("GPIO cleanup complete.")
