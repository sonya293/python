import socket
import threading

clients = []
lock = threading.Lock()


def send_all(message, sender=None):
    with lock:
        for client in clients:
            if client != sender:
                try:
                    client.send(message.encode("utf-8"))
                except:
                    clients.remove(client)
                    client.close()


def handle_client(client_socket, client_address):
    print(f"Клиент подключился: {client_address}")

    client_socket.send("Добро пожаловать в чат!".encode("utf-8"))
    send_all(f"Новый клиент подключился: {client_address}", client_socket)

    while True:
        try:
            data = client_socket.recv(1024)

            if not data:
                break

            message = data.decode("utf-8")
            print(f"{client_address}: {message}")

            send_all(f"{client_address}: {message}", client_socket)

        except:
            break

    with lock:
        if client_socket in clients:
            clients.remove(client_socket)

    client_socket.close()
    print(f"Клиент отключился: {client_address}")

    send_all(f"Клиент вышел из чата: {client_address}")


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5000))
server.listen()

print("Сервер запущен и ждет клиентов...")

while True:
    client_socket, client_address = server.accept()

    with lock:
        clients.append(client_socket)

    thread = threading.Thread(
        target=handle_client,
        args=(client_socket, client_address)
    )
    thread.start()