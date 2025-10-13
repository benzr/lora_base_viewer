### Display DDBoat locations 
The locations are given through LORA radio. The ground station communicate sequencially with the DDBoats to get their location.

### Ground Station - IP 172.20.25.199
On ground station the daemon "lora-server-daemon" is started at boot. To get its status, type :
```bash
journalctl -u lora-server-daemon.service 
```
It reads the file "boats_to_monitor.txt" located in "/home/pi/ddboat/c/lora-daemon" to define the DDBoats that will be asked to give their location. If you change the content of "boats_to_monitor.txt", you will have to restart the daemon :
```bash
sudo systemctl restart lora-server-daemon.service
```
If you want to execute the command manually for debug, first stop the  daemon, then start the command :
```bash
sudo systemctl stop lora-server-daemon.service
cd ~/ddboat/c/lora-daemon
./lora-server-daemon
```

### DDBoat - Check running lora-daemon on a DDBoat
On the DDBoat the communication is done via lora-daemon service. This can be monitored with the logs :
```bash
journalctl -u lora-daemon.service
```

### Monitor Laptop  - display the DDBoats locations
#### Step 1 - Set UDP bridge
On the monitor laptop, open a first teminal to execute the UDP bridge between the "lora-server-daemon" and the display programm :
```bash
cd ~/ddboat/lora_base_viewer
python3 link_lora_tcp.py
```

#### Debug (if needed)
If the LORA ground station isn't turned on, it can be replaced by a replay of the log files. Then in the first terminal write instead:
```bash
cd ~/ddboat/lora_base_viewer
python3 simulate_loratxt.py
```

#### Step 2 - Process the data to make a web display
On the monitor laptop, open a second terminal
```bash
cd ~/ddboat/lora_base_viewer
node websocket-server.js
```

#### Step 3 - Get the display in the browser
On the monitor laptop, start Firefox to display the URL :
```bash
file:///home/rob/ddboat/lora_base_viewer/ddboat.html
```
