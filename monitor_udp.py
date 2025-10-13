import socket
import time

UDP_IP = "172.20.26.77"  # '0.0.0.0' means all available network interfaces
UDP_IP = "172.20.26.74"  # '0.0.0.0' means all available network interfaces
#UDP_IP = "172.20.26.219"  # '0.0.0.0' means all available network interfaces
UDP_PORT = 17711      # Choose a port number that is not already in use
#UDP_PORT = 17712      # Choose a port number that is not already in use

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

sock.bind((UDP_IP, UDP_PORT))

print(f"En écoute pour les messages UDP sur {UDP_IP}:{UDP_PORT}...")

try:
    while True:
        data, addr = sock.recvfrom(1024)  # Buffer size of 1024 bytes
        print(f"Received message from {addr}: {data.decode('utf-8')}")

except Exception as e:
    print(f"Erreur pendant la communication avec {client_address}: {e}")
finally:
    pass

