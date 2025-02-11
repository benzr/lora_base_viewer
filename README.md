### Display DDBoat locations 
The locations are given through LORA radio. The ground station communicate sequencially with the DDBoats to get their location.

On ground station
```bash
cd ddboat/c/lora-daemon
./lora-server-daemon
```
On the DDBoat the communication is done via lora-daemon service. This can be monitored with the logs :
```bash
journalctl -u lora-daemon.service
```
On the monitor laptop, open a first teminal
```bash
cd ~/ddboat/lora_base_viewer
python3 link_lora_tcp.py
```

If the LORA ground station isn't turned on, it can be replaced by a replay of the log files. Then in the first terminal write instead:
```bash
cd ~/ddboat/lora_base_viewer
python3 simuate_loratxt.py
```

On the monitor laptop, open a second terminal
```bash
cd ~/ddboat/lora_base_viewer
node websocket-server.js
```

On the monitor laptop, start Firefox to display the URL :
```bash
file:///home/rob/ddboat/lora_base_viewer/ddboat.html
```
