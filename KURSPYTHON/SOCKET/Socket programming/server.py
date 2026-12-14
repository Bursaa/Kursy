import socket
import threading

HEADER = 64
PORT = 5050
SERVER = socket.gethostbyname(socket.gethostname())
ADDRES = (SERVER, PORT)
FORMAT = 'utf-8'
DISCONNECTED_MESSAGE = "disconnected"


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDRES)


def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    connected = True
    while connected:
        msg_length = conn.recv(HEADER).decode(FORMAT)
        if msg_length:
            msg_length = int(msg_length)
            msg = conn.recv(msg_length).decode(FORMAT)
            if msg == DISCONNECTED_MESSAGE:
                connected = False
            print(addr, ": ", msg)
            conn.send("Message recived".encode(FORMAT))





def start_server():
    server.listen()
    print("[LISTENING] Server is listening on: ", SERVER)
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target= handle_client, args=(conn, addr))
        thread.start()
        print("Active connections: ", threading.active_count() - 1)



print("Starting server..")
start_server()


