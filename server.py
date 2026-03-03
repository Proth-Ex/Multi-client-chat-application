import socket
import threading

HOST = socket.gethostname()
PORT = 2025
ADDR = (HOST, PORT)
FORMAT = 'utf-8'
HEADER = 64

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)

sockets = []

def handler(client, address):
    try:
        username_len = int(client.recv(HEADER).decode(FORMAT))
    except:
        print(f"[CONNECTION CLOSED BY {address[0]} : {address[1]}]")
        sockets.remove(client)
        client.close()

    if username_len:
        username = (client.recv(username_len)).decode(FORMAT)
        print(f"[CONNECTION ESTABLISHED TO {address[0]} : {address[1]}] with Username: {username}")

        print(f"[ACTIVE CONNECTIONS]: {active_conn}")

    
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
                if data == "disconnect":
                    print(f"[CONNECTION CLOSED BY {address[0]} : {address[1]}]")

                    client.close()
                    sockets.remove(client)

                    connected = False
                    break
                print(F"[{username}]: {data}")

                if len(sockets) > 1:
                    data = f"[{username}]: {data}"
                    for send_message in sockets:
                        if send_message != client:
                            try:
                                msg_len = (f"{len(data) :< {HEADER}}").encode(FORMAT)
                                send_message.send(msg_len + data.encode(FORMAT))
                            except:
                                continue
        break

server.listen() 

def start():
    while True:
        
        client, address = server.accept()

        sockets.append(client)

        handle = threading.Thread(target=handler, args=(client, address))
        handle.start()

        global active_conn
        active_conn = threading.activeCount() - 1
        
print("[SERVER STATUS]: ACTIVE")
start()
