#!/usr/bin/python3
import sys
from threading import Event, Thread

import RPi.GPIO as G


def cb(channel):
    print(f"Callback triggered on channel {channel}!")


def main():
    print(f"Python version: {sys.version}")
    print(f"RPi.GPIO version: {G.VERSION}")

    G.setmode(G.BCM)
    pin = 21

    # Try with PUD_UP first as it's often more reliable for testing with a simple wire to GND
    # But sticking to your PUD_DOWN for now.
    G.setup(pin, G.IN, pull_up_down=G.PUD_DOWN)

    print(f"Initial state of pin {pin}: {G.input(pin)}")

    # Try adding event detect with a larger bouncetime
    try:
        G.add_event_detect(pin, G.RISING, callback=cb, bouncetime=300)
        print(f"Event detect added on pin {pin}")
    except Exception as e:
        print(f"Failed to add event detect: {e}")

    print("Monitoring pin state. Press Ctrl+C to stop.")


if __name__ == "__main__":
    Thread(target=main, daemon=True).start()
    event = Event()
    try:
        event.wait()
    except KeyboardInterrupt:
        pass
    finally:
        G.cleanup()
