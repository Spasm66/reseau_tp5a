#!/usr/bin/python3
import sys
import socket

if len(sys.argv) < 2:
    print("Usage: python3 httpget.py <host>")
    sys.exit(1)

host = sys.argv[1]
port = 80

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.connect((host, port))
request = (
    f"GET / HTTP/1.1\r\n"
    f"Host: {host}\r\n"
    f"Connection: close\r\n\r\n"
)
s.sendall(request.encode("utf-8"))
try:
    while True:
        data = s.recv(4096)
        if not data:
            break
        print(data.decode("utf-8", errors="ignore"), end="")
except socket.timeout:
    print("Le serveur ne répond pas")
except socket.gaierror:
    print("Impossible de résoudre le nom d'hôte")
except BrokenPipeError:
    print("La connexion a été interrompue par le serveur")
except Exception as e:
    print(f"Autre inattendue : {e}")
finally:
    s.close()