import socket
import threading


def receive_messages(client):
    while True:
        try:
            data = client.recv(1024)

            if not data:
                break

            print("\n" + data.decode("utf-8"))
        except:
            break


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5000))

thread = threading.Thread(target=receive_messages, args=(client,))
thread.start()

while True:
    message = input()

    if message == "exit":
        break

    client.send(message.encode("utf-8"))

client.close()
print("Клиент отключился")