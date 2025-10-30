### Display DDBoat locations 
The locations are given through LORA radio. The ground station communicate sequencially with the DDBoats to get their location.

### Ground Station - IP 172.20.25.199
First test if the ground station has booted correctly and is seen on DARTAP
```bash
ping 172.20.25.199
```
If ping does not work, stop and restart ground  station. If DARTAP network is working, and, after some tries, the ground station is not visible, it's sd-card may be broken. Create a new sd-card from the image : /home/rob/ddboat/sdcard/sdcard-groundstation-20251029.img on LATITUDE130 laptop.

If ping works, open a terminal on on the ground station :
```bash
ssh pi@172.20.25.199
```
On the ground station the daemon "lora-server-daemon" is started at boot. To get its status, type :
```bash
journalctl -u lora-server-daemon.service 
```
It reads the file "boats_to_monitor.txt" located in "/home/pi/ddboat/c/lora-daemon" to define the DDBoats that will be asked to give their location. The file contain at each line the number of the ddboat to monitor. Adding ! before the nulber acts as a comment. In the following example, DDboats 7 and 10 are monitored :
```bash
207
!208
!209
210
```
If you have changed the content of "boats_to_monitor.txt", you will have to restart the daemon :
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
On the DDBoat the communication is done via lora-daemon service. After opening a terminal and connnecting via ssh to the DDBoat, this daemon can be monitored with the logs :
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

#### Debug (generaly not needed)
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
