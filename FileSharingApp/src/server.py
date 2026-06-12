"# File Sharing Server" 
import socket

def start_server():
    host = '0.0.0.0'
    port = 5001

    server_socket = socket.socket()
    server_socket.bind((host, port))
    server_socket.listen(1)
    print(f"📡 Server listening on {host}:{port}")

    conn, addr = server_socket.accept()
    print(f"✅ Connection from: {addr}")

    filename = conn.recv(1024).decode()
    print(f"Receiving file: {filename}")

    with open(filename, 'wb') as f:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            f.write(data)

    print("📂 File received successfully")
    conn.close()

if __name__ == '__main__':
    start_server()

