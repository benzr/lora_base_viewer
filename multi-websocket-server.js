const WebSocket = require('ws');
const net = require('net');

// Créer un serveur WebSocket
const wss = new WebSocket.Server({ port: 8080, host: '127.0.0.1' });
const wss1 = new WebSocket.Server({ port: 8081, host: '172.20.26.74' });

// Créer une connexion TCP
const tcpClient = new net.Socket();

// Connexion au serveur TCP
tcpClient.connect(3000, 'localhost', () => {
    console.log('Connecté au serveur TCP');
});

var boats={};

// // Fonction pour décoder une trame GPGLL
function parseGPGLL(data) {
    const index_at = data.indexOf('3:');
    let gpsId = data.slice(index_at + 2, index_at + 5);

    const index_dollar = data.indexOf('$');
    const index_semicolon = data.indexOf(';');
    // Exemple de trame GPGLL : $GPGLL,4811.9201,N,00300.8495,W,103339.000,A
    // Extraire les coordonnées latitude et longitude
    const time = data.slice(index_semicolon + 5);

    const parts = data.slice(index_dollar, index_semicolon).split(',');
    if (parts.length >= 7) {
        const latStr = parts[1];
        const lonStr = parts[3];
        // const gpsId = parts[7].trim();
        
        // Convertir les coordonnées GPGLL en degrés décimaux
        const latitude = parseNMEACoordinate(latStr, parts[2]);
        const longitude = parseNMEACoordinate(lonStr, parts[4]);

        const lastPosition = {
            latitude: latitude,
            longitude: longitude,
            gpsId: gpsId,
            time: time
        };

        return { latitude, longitude, gpsId ,time};
    }
    return null;
}

// Fonction pour convertir une coordonnée NMEA en degrés décimaux
function parseNMEACoordinate(coordStr, direction) {
    const index = coordStr.indexOf('.');
    const degrees = parseInt(coordStr.slice(0, index - 2), 10);
    const minutes = parseFloat(coordStr.slice(index - 2));
    let decimal = degrees + (minutes / 60);
    if (direction === 'S' || direction === 'W') {
        decimal = -decimal;
    }
    return decimal;
}

// Transmettre les données TCP aux clients WebSocket
tcpClient.on('data', (data) => {
    // Convertir les données en chaîne et nettoyer les éventuels caractères supplémentaires
    console.log('Données reçues du serveur TCP:', data.toString().trim());
    const message = data.toString().trim();
    const position = parseGPGLL(message);
    if (position) {
        if (position.latitude && position.longitude)
        {boats[position.gpsId] = {latitude: position.latitude, longitude: position.longitude, time: position.time};
        console.log(boats);}
    }
    
    // Envoyer le message aux clients WebSocket connectés
    wss.clients.forEach((client) => {
        if (client.readyState === WebSocket.OPEN) {
            var message_to_send = JSON.stringify(boats);
            message_to_send = message_to_send + '!' + wss.clients.size;
            // console.log('Transmettre au client WebSocket:', message_to_send);
            client.send(message_to_send);
        }
    });
    
    // Envoyer le message aux clients WebSocket connectés
    wss1.clients.forEach((client1) => {
        if (client1.readyState === WebSocket.OPEN) {
            var message_to_send = JSON.stringify(boats);
            message_to_send = message_to_send + '!' + wss1.clients.size;
            // console.log('Transmettre au client WebSocket:', message_to_send);
            client1.send(message_to_send);
        }
    });
});

// Gestion des connexions WebSocket
wss.on('connection', (ws) => {
    console.log('Client WebSocket connecté');
    wss.clients.forEach((client) => {
        if (client.readyState === WebSocket.OPEN) {
            var message_to_send = JSON.stringify(boats);
            //add the number of clients connected
            message_to_send = message_to_send + '!' + wss.clients.size;
            // console.log('Transmettre au client WebSocket:', message_to_send);
            client.send(message_to_send);
        }
    });
    
    ws.on('message', (message) => {
        console.log('Message reçu du client WebSocket:', message);
    });

    ws.on('close', () => {
        console.log('Client WebSocket déconnecté');
    });
});

console.log('Serveur WebSocket écoute sur le port 8080');

// Gestion des connexions WebSocket
wss1.on('connection', (ws1) => {
    console.log('Client WebSocket1 connecté');
    wss1.clients.forEach((client) => {
        if (client.readyState === WebSocket.OPEN) {
            var message_to_send = JSON.stringify(boats);
            //add the number of clients connected
            message_to_send = message_to_send + '!' + wss1.clients.size;
            // console.log('Transmettre au client WebSocket:', message_to_send);
            client.send(message_to_send);
        }
    });
    
    ws1.on('message', (message) => {
        console.log('Message reçu du client WebSocket1:', message);
    });

    ws1.on('close', () => {
        console.log('Client WebSocket1 déconnecté');
    });
});

console.log('Serveur WebSocket1 écoute sur le port 8081');
