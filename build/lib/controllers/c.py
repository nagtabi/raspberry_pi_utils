import RPi.GPIO as GPIO


class C:
    """
    A utility class providing constant mappings for RPi.GPIO values.
    This serves as a centralized abstraction layer for GPIO modes, states, and configurations.
    """
    
    # Pin Modes
    OUT = GPIO.OUT
    IN = GPIO.IN
    
    # Logic States
    ON = GPIO.HIGH
    OFF = GPIO.LOW
    
    # Pull-up/down Configuration
    PULL_UP = GPIO.PUD_UP
    PULL_DOWN = GPIO.PUD_DOWN
    PULL_OFF = GPIO.PUD_OFF
    
    # Edge Detection
    RISING = GPIO.RISING
    FALLING = GPIO.FALLING
    BOTH = GPIO.BOTH
    
    # Pin Numbering Systems
    BCM = GPIO.BCM
    BOARD = GPIO.BOARD
    
    # Specialized Interfaces
    SERIAL = GPIO.SERIAL
    SPI = GPIO.SPI
    I2C = GPIO.I2C
    HARD_PWM = GPIO.HARD_PWM
