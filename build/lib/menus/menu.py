"""
This module provides a console-based Menu class for creating interactive
CLI applications.
"""
import subprocess
from collections import OrderedDict
from typing import Callable


class Menu:
    """
    A class to create and manage a console-based menu system.

    """

    def __init__(self, title: str = "Menu", error_text: str = "Wrong key"):
        """
        Initialize the Menu.

        Args:
            title (str): The title of the menu to be displayed. Defaults to "Menu".
            error_text (str): Text to display on invalid input. Defaults to "Wrong key".
        """
        self.__menus = OrderedDict()
        self.__menu_text = ""
        self.__title = title
        self.__error_text = error_text

    def add_menu_item(self, key: str, menu_action: Callable[[], None | bool],
                      description: str = "", **kwargs):
        """
        Add a new item to the menu.

        Args:
            key (str): The key (hotkey) the user must type to select this option.
            menu_action (Callable[[], None | bool]): The function to execute when selected.
                                                     Return True to exit the menu loop.
            description (str): The description text to display for this item.
            **kwargs: Keyword parameters for the callable function.
        """
        self.__menus[key] = (description, menu_action, kwargs)
        self.__create_menu_text()

    def remove_menu_item(self, key: str):
        """
        Remove an item from the menu by its key.

        Args:
            key (str): The key of the item to remove.
        """
        self.__menus.pop(key)
        self.__create_menu_text()

    def remove_all_menu_item(self, exit_key: str = "x", exit_text: str = "",
                             menu_action: Callable[[], None | bool] = lambda: True):
        """
        Clear all menu items and add a default exit option.

        Args:
            exit_key (str): The key used for the exit option. Defaults to "x".
            exit_text (str, optional): Description for the exit option. Defaults to "Exit".
            menu_action (Callable): Action for the exit option. Defaults to returning True.
        """
        self.__menus.clear()
        self.add_menu_item(exit_key, menu_action, exit_text or "Exit")

    def show_menu(self, choose_text: str = "Choose an option: ",
                  continue_text: str = "Press Enter to continue..."
                  ):
        """
        Start the main menu loop. Clears the console, draws the menu, and waits for input.

        Args:
            choose_text (str): Prompt text for user input.
            continue_text (str): Text displayed to pause execution after an action.
        """
        out: bool = False
        self.__clear_console()
        while not out:
            self.__draw_menu()
            menu_key = input(choose_text)
            self.__clear_console()
            attrs = {}
            if menu_key in self.__menus.keys():
                attrs = self.__menus[menu_key][2]

            out = self.__menus.get(menu_key, ("", self.__wrong_key))[1](**attrs)
            if not out:
                input(continue_text)
                self.__clear_console()

    def __wrong_key(self):
        """Print the error text when an invalid key is provided."""
        print(self.__error_text)

    def __draw_menu(self):
        """Print the pre-formatted menu text to the console."""
        print(self.__menu_text)

    def __order_keys(self) -> list[str]:
        """
        Get a sorted list of menu keys.

        Returns:
            list[str]: The menu keys sorted alphanumerically.
        """
        ordered_keys = list(self.__menus.keys())
        ordered_keys.sort()
        return ordered_keys

    def __create_menu_text(self):
        """
        Rebuild the formatted menu string based on the current keys and descriptions.
        This is called whenever items are added or removed.
        """
        self.__menu_text = f"{self.__title}\n"
        for key in self.__order_keys():
            value = self.__menus[key][0]
            self.__menu_text += f"\t{key} - {value}\n"

    @staticmethod
    def __clear_console():
        """
        Clear the console screen.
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
