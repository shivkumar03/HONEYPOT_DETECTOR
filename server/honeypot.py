import socket
import threading
from logger import log_attack
from detector import detect_bruteforce

HOST = "0.0.0.0"

# Fake vulnerable ports
PORTS = [2121, 2222, 2323, 8080]

def handle_client(conn, addr, port):
    ip = addr[0]
    print(f"[+] Connection from {ip} on port {port}")

    try:
        conn.send(b"Welcome to Secure Server\nLogin: ")

        data = conn.recv(1024).decode(errors="ignore")

        # log attack
        log_attack(ip, port, data)

        # detect brute force
        if detect_bruteforce(data):
            print(f"[!!!] Possible brute force from {ip}")

        conn.close()

    except Exception as e:
        print("Error:", e)


def start_port(port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, port))
    server.listen(5)

    print(f"[+] Honeypot listening on port {port}")

    while True:
        conn, addr = server.accept()
        threading.Thread(
            target=handle_client,
            args=(conn, addr, port),
            daemon=True
        ).start()


def start_honeypot():
    for port in PORTS:
        threading.Thread(
            target=start_port,
            args=(port,),
            daemon=True
        ).start()

    while True:
        pass