import os

import RPi.GPIO as GPIO

path = os.path.dirname(os.path.abspath(__file__))
path = path.replace("controllers", "resources/pin_map.txt")
print(path)


# TODO: install resources directory

class Board:
    pin_mapping = {3: 2, 5: 3, 7: 4, 8: 14, 10: 15, 11: 17, 12: 18, 13: 27, 15: 22, 16: 23,
                   18: 24, 19: 10, 21: 9, 22: 25, 23: 11, 24: 8, 26: 7, 27: 0, 28: 1, 29: 5, 31: 6,
                   32: 12, 33: 13, 35: 19, 36: 16, 37: 26, 38: 20, 40: 21}

    @classmethod
    def pin_map(cls):
        text = ""
        with open(path, "r") as f:
            text = f.read()
        for pin, io in cls.pin_mapping.items():
            func = "OUT" if GPIO.gpio_function(io) == 0 else "IN "

            pin_name = f"X{pin}" if pin > 9 else f"X0{pin}"
            text = text.replace(pin_name, f"{func}")

        return text

    @classmethod
    def raspberry_info(cls):
        info = GPIO.RPI_INFO
        text = ""
        for key, value in info.items():
            text += f"{key}: {value}\n"

        return text


if __name__ == '__main__':
    GPIO.setmode(GPIO.BCM)

    print(Board.pin_map())
    print(Board.raspberry_info())
    # GPIO.cleanup()
