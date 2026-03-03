import socket
import threading
import sys

HOST = socket.gethostname()
PORT = 2025
ADDR = (HOST, PORT)
FORMAT = 'utf-8'
HEADER = 64

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDR)

client.setblocking(False)

username = input("Username: ")

user_len = f"{len(username):<{HEADER}}".encode(FORMAT)
client.send(user_len + username.encode(FORMAT))

def processor():
    while True:
        
        connected = True
        
        while connected:
            
            try:
                data_len = int(client.recv(HEADER).decode(FORMAT))
            except:
                connected = False
                break
            
            if data_len:
                data = client.recv(data_len).decode(FORMAT)
                print(data)

def sender():
    msg_len = f"{len(msg):<{HEADER}}".encode(FORMAT)
    client.send(msg_len + msg.encode(FORMAT))


def handler():
    recver = threading.Thread(target=processor)
    recver.start()

    while True:
        
        global msg
        try:
            msg = input()
            if msg == "disconnect":
                sender()
                client.close()
                break
            sender()
        except:
            client.close()
            break
    sys.exit()

handler()
