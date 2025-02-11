import socket
import time

# Paramètres du serveur
HOST = '127.0.0.1'  # Écoute sur toutes les interfaces réseau disponibles
PORT = 3000        # Port du serveur TCP

UDP_IP = "172.20.26.77"  # '0.0.0.0' means all available network interfaces
UDP_IP = "172.20.26.74"  # '0.0.0.0' means all available network interfaces
#UDP_IP = "172.20.26.219"  # '0.0.0.0' means all available network interfaces
UDP_PORT = 17711      # Choose a port number that is not already in use
#UDP_PORT = 17712      # Choose a port number that is not already in use

# Création d'un socket TCP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Liaison du socket à l'adresse et au port spécifiés
server_socket.bind((HOST, PORT))

sock.bind((UDP_IP, UDP_PORT))

# Configuration du serveur pour écouter les connexions entrantes (jusqu'à 5 connexions en attente)
server_socket.listen(5)
print(f"Serveur en écoute sur {HOST}:{PORT}...")
print(f"En écoute pour les messages UDP sur {UDP_IP}:{UDP_PORT}...")


try:
    while True:
        # Acceptation d'une nouvelle connexion
        client_socket, client_address = server_socket.accept()
        print(f"Connexion acceptée de {client_address}")

        # Gestion de la connexion avec le client
        try:
            while True:
                data, addr = sock.recvfrom(1024)  # Buffer size of 1024 bytes
                print(f"Received message from {addr}: {data.decode('utf-8')}")
                client_socket.sendall(data)

        except Exception as e:
            print(f"Erreur pendant la communication avec {client_address}: {e}")
        finally:
            # Fermeture de la connexion avec le client
            client_socket.close()
            print(f"Connexion fermée avec {client_address}")

except KeyboardInterrupt:
    print("\nInterruption du serveur.")

finally:
    # Fermeture du socket du serveur
    server_socket.close()
    print("Serveur arrêté.")
