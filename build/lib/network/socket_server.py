import socket
from threading import Thread
from typing import Callable, Any

from network._background import _Background
from network._fake_thread import _FakeThread
from network.socet_request import SocketRequest


class SocketServer:
    """
    A simple TCP socket server that handles incoming connections using a callback mechanism.
    Supports both synchronous and asynchronous listening, and can process requests
    in the foreground or background.
    """
    __executioners = (_Background, _FakeThread)

    def __init__(self, port: int, host: str = "",
                 callback: Callable[[SocketRequest, Any], None] = lambda r: None,
                 callback_in_foreground: bool = True):
        """
        Initializes the socket server.

        :param port: The port to bind the server to.
        :param host: The host address (defaults to empty string for all interfaces).
        :param callback: Function to handle a SocketRequest.
        :param callback_in_foreground: If True, uses _FakeThread (sync); if False, uses _Background (async).
        """
        self.__server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.__server_socket.bind((host, port))
        self.__server_socket.listen()
        self.callback = callback
        # Select execution strategy: index 0 is _Background, index 1 is _FakeThread
        self.__executioner = self.__executioners[callback_in_foreground]

    def start_listening(self, *args, **kwargs):
        """
        Starts a blocking loop that accepts connections and dispatches them to the callback.

        :param args: Additional positional arguments to pass to the callback.
        :param kwargs: Additional keyword arguments to pass to the callback.
        """
        while True:
            try:
                client_socket, address = self.__server_socket.accept()
                data = (SocketRequest(client_socket, address), *args)
                # Dispatch based on the chosen executioner (_Background or _FakeThread)
                self.__executioner(self.callback, *data, **kwargs).start()
            except socket.error:
                break

    def start_listening_async(self, *args, **kwargs):
        """
        Starts the listening loop in a background daemon thread.
        """
        Thread(target=self.start_listening, args=args, kwargs=kwargs, daemon=True).start()

    def stop_listening(self):
        """
        Closes the server socket to stop listening for new connections.
        """
        self.__server_socket.close()
