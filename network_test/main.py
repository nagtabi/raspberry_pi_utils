"""
This script acts as a client for testing the SocketServer functionality.
It connects to a specified host and port, sends JSON-formatted requests,
and prints the server's response.
"""
import json
import socket

# Get hostname and IP address of the current machine (client)
hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)

# Define the target host for the server.
# This should be the IP address or hostname where the SocketServer is running.
host = "ubuntuserver.local" # Example host, replace with actual server address

# JSON request format: {"operation_name": "some_method", "attrs":{"key1":"value1",...,"key_n":"value_n"}}
# The 'operation_name' specifies the server-side function to call,
# and 'attrs' contains keyword arguments for that function.

try:
    while True:
        # Create a new socket for each request
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Prompt user to press Enter to send a new request
        new_sate = input("Please press enter to send a request\n")
        
        # --- Example JSON payloads (uncomment one to test) ---
        # Request for 'help' operation with no attributes
        # text = json.dumps({"operation_name": "help", "attrs": {}})
        
        # Request for 'some_method' with 'x' and 'y' attributes
        # text = json.dumps({"operation_name": "some_method", "attrs": {"x": 32, "y": 45}})
        
        # Request to toggle an LED (assuming server has a 'toggle_led' function)
        text = json.dumps({"operation_name": "toggle_led", "attrs": {}})
        
        # Request for 'pin_map' operation
        # text = json.dumps({"operation_name": "pin_map", "attrs": {}})
        
        # Connect to the server
        client_socket.connect((host, 3456)) # Connect to port 3456
        
        # Send the JSON request encoded as UTF-8
        client_socket.sendall(text.encode("UTF-8"))
        
        # Receive the server's response (up to 1024 bytes) and decode it
        input_message = client_socket.recv(1024)
        print(f"Server response: {input_message.decode('UTF-8')}")
        
        # Close the client socket
        client_socket.close()
        
except KeyboardInterrupt:
    print("\nClient stopped by user (KeyboardInterrupt).")
    pass
except ConnectionRefusedError:
    print(f"Connection refused. Is the server running at {host}:3456?")
except Exception as e:
    print(f"An error occurred: {e}")

