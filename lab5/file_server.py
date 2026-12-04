import socket
import ssl
import os

host = ""
port = 9000
storage_dir = "storage"
os.makedirs(storage_dir, exist_ok=True)

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")

server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_sock.bind((host, port))
server_sock.listen(5)

print("encrypted file storage server listening on port " + str(port) + "...")

while True:
    client_sock, addr = server_sock.accept()
    print("connection from: " + str(addr))

    try:
        conn = context.wrap_socket(client_sock, server_side=True)
        print("tls encryption active: " + str(conn.cipher()))

        filename = conn.recv(1024).decode("utf-8").strip()
        if not filename:
            conn.close()
            continue

        filename = os.path.basename(filename)
        conn.send(b"READY")

        filepath = os.path.join(storage_dir, filename)
        with open(filepath, "wb") as f:
            while True:
                chunk = conn.recv(4096)
                if not chunk:
                    break
                f.write(chunk)

        print("saved encrypted upload to: " + filepath)
        conn.close()
    except ssl.SSLError as e:
        print("ssl error: " + str(e))
        client_sock.close()
