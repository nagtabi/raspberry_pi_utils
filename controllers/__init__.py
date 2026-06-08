import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BCM)


def gpio_cleanup(pins=None):
    GPIO.cleanup(pins)
