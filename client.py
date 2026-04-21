import socket
import psutil
import json
import time
from datetime import datetime
import platform
import random

SERVER_IP = "127.0.0.1"
PORT = 9999

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

node_id = f"{platform.node()}_{random.randint(1, 1000)}"

while True:

    metrics = {
        "cpu_percent": psutil.cpu_percent(),
        "ram_percent": psutil.virtual_memory().percent,
        "disk_percent": psutil.disk_usage('/').percent
    }

    payload = {
        "node_id": node_id,
        "timestamp": datetime.now().isoformat(),
        "metrics": metrics
    }

    message = json.dumps(payload)

    sock.sendto(message.encode(), (SERVER_IP, PORT))

    print("Sent:", message)

    time.sleep(5)