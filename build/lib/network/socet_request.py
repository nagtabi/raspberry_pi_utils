import socket


class SocketRequest:
    """
    Wraps a client socket connection to simplify reading data and sending replies.
    Supports context management for automatic resource cleanup.
    """
    def __init__(self, client_socket: socket.socket, address: tuple):
        """
        Initializes the request by receiving and decoding initial data.

        :param client_socket: The socket object for the connected client.
        :param address: The address (IP, port) of the client.
        """
        self.__client_socket = client_socket
        self.address = address
        # Reads the first 1024 bytes and decodes it as UTF-8
        self.message = self.__client_socket.recv(1024).decode("UTF-8")

    def reply_and_close(self, message: str):
        """
        Sends a response to the client and closes the connection.

        :param message: The string message to send.
        """
        self.__client_socket.sendall(message.encode("UTF-8"))
        self.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

    def close(self):
        """
        Closes the client socket.
        """
        self.__client_socket.close()
