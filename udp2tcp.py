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


# Création d'un socket TCP
HOST = '127.0.0.1'  # Écoute sur toutes les interfaces réseau disponibles
PORT = 3000        # Port du serveur TCP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Liaison du socket à l'adresse et au port spécifiés
server_socket.bind((HOST, PORT))
# Configuration du serveur pour écouter les connexions entrantes (jusqu'à 5 connexions en attente)
server_socket.listen(5)
print(f"Serveur en écoute sur {HOST}:{PORT}...")

# Acceptation d'une nouvelle connexion
# need node multi-websocket-server.js to be started to init the connexion
client_socket, client_address = server_socket.accept()
print(f"Connexion acceptée de {client_address}")

while True:
    try:
        while True:
            data, addr = sock.recvfrom(1024)  # Buffer size of 1024 bytes
            print(f"Received message from {addr}: {data.decode('utf-8')}")
            try:
                client_socket.sendall(data)
            except:
                print ("error sending from UDP to TCP")

    except Exception as e:
        print(f"Erreur pendant la communication avec {client_address}: {e}")



# Fermeture de la connexion avec le client
client_socket.close()
print(f"Connexion fermée avec {client_address}")
# Fermeture du socket du serveur
server_socket.close()
print("Serveur arrêté.")
