import socket
import threading

name = input("choose a name: ")

host = '127.0.0.1'
port = 55555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, port))

def get_messages():

    while True:
        try:
            message = client.recv(1024).decode('utf-8')

            if message == 'Name':
                client.send(name.encode('utf-8'))
            else:
                print(message)
        except:
            print("error")
            client.close()
            break

def write_message():
    while True:
        text = input("")
        if text.strip():
            message = f"{name}: {text}"
            client.send(message.encode('utf-8'))

reciv_thread = threading.Thread(target=get_messages)
reciv_thread.start()

write_message()