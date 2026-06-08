"""
This module provides a console-based Menu class for creating interactive
CLI applications.
"""
import subprocess
from collections import OrderedDict
from typing import Callable, Any


class Menu:
    """
    A class to create and manage a console-based menu system.
    It allows defining menu items with associated actions (callbacks) and provides
    a loop to display the menu and handle user input.
    """

    def __init__(self, title: str = "Menu", error_text: str = "Wrong key"):
        """
        Initialize the Menu.

        :param title: The title of the menu to be displayed. Defaults to "Menu".
        :param error_text: Text to display on invalid input. Defaults to "Wrong key".
        """
        self.__menus = OrderedDict()
        self.__menu_text = ""
        self.__title = title
        self.__error_text = error_text

    def add_menu_item(self, key: str, menu_action: Callable[..., None | bool],
                      description: str = "", **kwargs: Any):
        """
        Add a new item to the menu.

        :param key: The key (hotkey) the user must type to select this option.
        :param menu_action: The function to execute when selected.
                            It can optionally return True to exit the menu loop.
        :param description: The description text to display for this item.
        :param kwargs: Keyword arguments to be passed to the `menu_action` callable.
        """
        self.__menus[key] = (description, menu_action, kwargs)
        self.__create_menu_text()

    def remove_menu_item(self, key: str):
        """
        Remove an item from the menu by its key.

        :param key: The key of the item to remove.
        """
        if key in self.__menus:
            self.__menus.pop(key)
            self.__create_menu_text()

    def remove_all_menu_item(self, exit_key: str = "x", exit_text: str = "",
                             menu_action: Callable[[], None | bool] = lambda: True):
        """
        Clear all menu items and add a default exit option.

        :param exit_key: The key used for the exit option. Defaults to "x".
        :param exit_text: Description for the exit option. Defaults to "Exit".
        :param menu_action: Action for the exit option. Defaults to returning True to exit the menu.
        """
        self.__menus.clear()
        self.add_menu_item(exit_key, menu_action, exit_text or "Exit")

    def show_menu(self, choose_text: str = "Choose an option: ",
                  continue_text: str = "Press Enter to continue..."
                  ):
        """
        Start the main menu loop. Clears the console, draws the menu, and waits for input.
        The loop continues until a menu action returns True.

        :param choose_text: Prompt text for user input.
        :param continue_text: Text displayed to pause execution after an action, before redrawing the menu.
        """
        out: bool = False
        self.__clear_console()
        while not out:
            self.__draw_menu()
            menu_key = input(choose_text)
            self.__clear_console()

            # Get the action and its kwargs, defaulting to a wrong_key handler if key not found
            description, action, attrs = self.__menus.get(menu_key, ("", self.__wrong_key, {}))

            # Execute the action
            out = action(**attrs)

            if not out:
                input(continue_text)
                self.__clear_console()

    def __wrong_key(self) -> bool:
        """
        Internal method to print the error text when an invalid key is provided.
        :return: Always returns False to keep the menu loop running.
        """
        print(self.__error_text)
        return False

    def __draw_menu(self):
        """
        Internal method to print the pre-formatted menu text to the console.
        """
        print(self.__menu_text)

    def __order_keys(self) -> list[str]:
        """
        Internal method to get a sorted list of menu keys.

        :return: The menu keys sorted alphanumerically.
        """
        ordered_keys = list(self.__menus.keys())
        ordered_keys.sort()
        return ordered_keys

    def __create_menu_text(self):
        """
        Internal method to rebuild the formatted menu string based on the current keys and descriptions.
        This is called whenever items are added or removed to ensure the displayed menu is up-to-date.
        """
        self.__menu_text = f"{self.__title}\n"
        for key in self.__order_keys():
            description = self.__menus[key][0]
            self.__menu_text += f"\t{key} - {description}\n"

    @staticmethod
    def __clear_console():
        """
        Static method to clear the console screen using a subprocess call.
        Works on Unix-like systems.
        """
        subprocess.run("clear")

# if __name__ == '__main__':
#     menu = Menu()
#     menu.add_menu_item("p", lambda: print("hello menu"), "Print text")
#     menu.add_menu_item("v", lambda a=31: print(f"txt: {a}"), "Button callback")
#     menu.add_menu_item("x", lambda: True, "Exit")
#     sub_menu = Menu()
#     sub_menu.add_menu_item("v", lambda: print("hello sub menu"), "Print text")
#     sub_menu.add_menu_item("x", lambda: True, "Exit submenu")
#     menu.add_menu_item("s", sub_menu.show_menu, "Show sub menu")
#     menu.show_menu()
