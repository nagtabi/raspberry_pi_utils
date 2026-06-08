import RPi.GPIO as GPIO
from timer import Timer

from controllers import gpio_cleanup
from controllers.button import Button
from controllers.c import C
from controllers.interrupt_button import InterruptButton
from controllers.out_pin import OutPin
from controllers.pol_button_handler import PollButtonHandler
from system.program_flow_control import ProgramFlowControl


def button_callback(bt: Button):
    print(f"Here we go poll button: {bt.last_time_clicked}, {bt.name}")


def bt_callback_factory():
    # count = 0

    def wrapper(source: Button):
        # nonlocal count
        # count += 1
        source.count += 1
        print(f"name: {source.name}, count: {source.count}")

    return wrapper


def bt_toggle_led_on_off(out: OutPin):
    out.change_state()


GPIO.setmode(GPIO.BCM)

out_pin = OutPin(12, C.OFF, name="LED pin")
button = InterruptButton(pin=21, callback=lambda bt: bt_toggle_led_on_off(out_pin),
                         pull_up_down=C.PULL_DOWN, bounce_time=200,
                         name="Interrupt test", count=0)
# poll_button = PollButton(pin=21, callback=button_callback, pull_up_down=GPIO.PUD_DOWN, bounce_time=200,
#                          name="Poll test button")
control = ProgramFlowControl()

# PollButtonHandler.add_button(poll_button)
# PollButtonHandler.start_listening()

volt = out_pin.pulse_with_modulation(100, 100)
print(f"PWM: {volt}")


def timer_callback():
    pass


def fading_led_factory(out_p: OutPin = out_pin, duty_c=0):
    increase = 2
    multiplier = {0: -1, 100: -1}

    def wrapper():
        nonlocal increase, duty_c
        duty_c += increase
        increase *= multiplier.get(duty_c, 1)
        # print(f"Duty cycle: {duty_c}, increase: {increase}")
        out_p.change_duty_cycle(duty_c)

    return wrapper


timer = Timer(tick=0.012, repeat=True, callback=fading_led_factory(), daemon=True)
timer.start()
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
# control.main_loop(lambda: print("Background loop"), step_sleep_time=1, clean_up=lambda: print("Clean up"))
control.wait()
print("End of program")
PollButtonHandler.stop_listening()
# GPIO.cleanup()
out_pin.stop_pulse_with_modulation()
timer.stop_immediately()
gpio_cleanup()
