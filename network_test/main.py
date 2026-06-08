import json
import socket

hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)

host = "ubuntuserver.local"
# json format: {"operation_name": "some_method", "attrs":{"key1":"value1",...,"key_n":"value_n"}}
try:
    while True:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        new_sate = input("Please press enter\n")
        # text = json.dumps({"operation_name": "help", "attrs": {}})
        # text = json.dumps({"operation_name": "some_method", "attrs": {"x": 32, "y": 45}})
        text = json.dumps({"operation_name": "toggle_led", "attrs": {}})
        # text = json.dumps({"operation_name": "pin_map", "attrs": {}})
        client_socket.connect((host, 3456))
        client_socket.sendall(text.encode("UTF-8"))
        input_message = client_socket.recv(1024)
        print(input_message.decode("UTF-8"))
        client_socket.close()
except KeyboardInterrupt:
    pass

#
