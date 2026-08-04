import socket
import threading

host = '127.0.0.1'
port = 55555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()

clients = []
names = []

def broadcast(message, _send_client_=None):
    for client in clients:
        try:
            client.send(message)
        except:
            pass

def handle_client(client):
    while True:
        try:

            message = client.recv(1024)
            if message:
                broadcast(message)
            else:
                remove_client(client)
                break
        except:
            remove_client(client)
            break

def remove_client(client):
    if client in clients:
        index = clients.index(client)
        name = names[index]

        clients.remove[client]
        names.remove[name]

        broadcast(f'{name} has left the chat'.encode('utf-8'))
        print(f'{name} disconnected')

def recieve():
    print(f'Server running on {host}:{port}...')

    while True:
        client , adress = server.accept()
        print(f"Connected with {str(adress)}")

        client.send('Name'.encode('utf-8'))
        name = client.recv(1024).decode('utf-8')

        names.append(name)
        clients.append(client)
        print(f"Name of client {name}")
        broadcast(f"{name} has joined the chat".encode('utf-8'))
        client.send("Connected!".encode('utf-8'))

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

if __name__ == "__main__":
    recieve()