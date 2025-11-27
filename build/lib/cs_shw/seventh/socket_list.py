import socket

# List all functions and attributes in the socket package
print("Functions and attributes in socket module:")
socket_functions = dir(socket)
for func in socket_functions:
    print(func)
