import socket
import sys
import math
from multiprocessing import Process


def handle_client(s_sock, s_addr):
    menu = (
        "\n--- online calculator ---\n"
        "1. logarithmic (log10)\n"
        "2. square root (sqrt)\n"
        "3. exponential (exp)\n"
        "4. exit\n"
    )
    s_sock.sendall(menu.encode("utf-8"))

    while True:
        data = s_sock.recv(1024).decode("utf-8").strip()
        if not data or data == "4":
            print(f"client {s_addr[0]}:{s_addr[1]} disconnected.")
            break

        try:
            option, num_str = data.split(":")
            num = float(num_str)

            if option == "1":
                if num <= 0:
                    result = "error: log requires a positive number"
                else:
                    result = f"log({num}) = {math.log10(num):.4f}"
            elif option == "2":
                if num < 0:
                    result = "error: sqrt requires a non-negative number"
                else:
                    result = f"sqrt({num}) = {math.sqrt(num):.4f}"
            elif option == "3":
                result = f"exp({num}) = {math.exp(num):.4f}"
            else:
                result = "error: invalid option"
        except Exception as e:
            result = f"error: {str(e)}"

        print(f"[{s_addr[0]}:{s_addr[1]}] request '{data}' -> {result}")
        s_sock.sendall(result.encode("utf-8"))

    s_sock.close()


if __name__ == "__main__":
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("", 8889))
    s.listen(5)
    print("calculator server listening on port 8889...")

    try:
        while True:
            s_sock, s_addr = s.accept()
            print(f"connected to: {s_addr[0]}:{s_addr[1]}")
            p = Process(target=handle_client, args=(s_sock, s_addr))
            p.start()
            s_sock.close()
    except KeyboardInterrupt:
        print("\nshutting down server...")
    finally:
        s.close()
