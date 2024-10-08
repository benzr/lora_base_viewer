import socket
import time

# Paramètres du serveur
HOST = '127.0.0.1'  # Écoute sur toutes les interfaces réseau disponibles
PORT = 3000        # Port du serveur TCP

# Création d'un socket TCP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Liaison du socket à l'adresse et au port spécifiés
server_socket.bind((HOST, PORT))

# Configuration du serveur pour écouter les connexions entrantes (jusqu'à 5 connexions en attente)
server_socket.listen(5)
print(f"Serveur en écoute sur {HOST}:{PORT}...")


f_in=open("udp_20241003.log", "r", encoding='latin-1')

lines = f_in.readlines()

try:
    while True:
        # Acceptation d'une nouvelle connexion
        client_socket, client_address = server_socket.accept()
        print(f"Connexion acceptée de {client_address}")

        # Gestion de la connexion avec le client
        try:
            while True:
                for line in lines:
                    client_socket.sendall((line).encode('utf-8'))
                    time.sleep(2)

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
