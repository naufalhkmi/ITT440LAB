import socket

s = socket.socket()
print("berjaya buat soket")

port = 8888
s.bind(("", port))
print("berjaya bind soket di port: " + str(port))

s.listen(5)
print("soket tengah menunggu client!")

while True:
    c, addr = s.accept()
    print("dapat capaian dari: " + str(addr))
    c.send(b'terima kasih!')
    buffer = c.recv(1024)
    print(buffer)
    c.close()
