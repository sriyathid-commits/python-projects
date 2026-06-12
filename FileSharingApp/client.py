import socket
import os

def send_file(filename):
    host = '127.0.0.1'  # Change to server IP if needed
    port = 5001

    client_socket = socket.socket()
    client_socket.connect((host, port))

    client_socket.send(filename.encode())

    with open(filename, 'rb') as f:
        data = f.read(1024)
        while data:
            client_socket.send(data)
            data = f.read(1024)

    print("📤 File sent successfully")
    client_socket.close()

if __name__ == '__main__':
    file_to_send = input("Enter file path to send: ")
    if os.path.exists(file_to_send):
        send_file(file_to_send)
    else:
        print("⚠️ File not found")
