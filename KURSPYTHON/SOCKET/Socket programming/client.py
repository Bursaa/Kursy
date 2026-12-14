import socket

HEADER = 64
PORT = 5050
SERVER = "192.168.8.109"
ADDRES = (SERVER, PORT)
FORMAT = 'utf-8'
DISCONNECTED_MESSAGE = "disconnected"

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDRES)


def send(msg):
    message = msg.encode(FORMAT)
    message_length = len(message)
    send_length = str(message_length).encode(FORMAT)
    send_length += b' ' * (HEADER - len(send_length))
    client.send(send_length)
    client.send(message)
    print(client.recv(2048).decode(FORMAT))


send("Hello world")
send("Hello world")
send("Hello world")
send("Hello Filip")
send(DISCONNECTED_MESSAGE)