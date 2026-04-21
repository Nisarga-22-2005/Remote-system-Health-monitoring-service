import socket
import threading
import json
import time
from datetime import datetime

HOST = "0.0.0.0"
PORT = 9999

THRESHOLDS = {
    "cpu_percent":  80.0,
    "ram_percent":  85.0,
    "disk_percent": 90.0,
}

node_data     = {}
node_lock     = threading.Lock()
total_packets = 0
total_alerts  = 0
start_time    = time.time()
count_lock    = threading.Lock()


def log(msg):
    print(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  {msg}")


def check_thresholds(node_id, metrics):
    global total_alerts
    for metric, limit in THRESHOLDS.items():
        val = metrics.get(metric)
        if val is not None and float(val) > limit:
            with count_lock:
                total_alerts += 1
            log(f"ALERT | {node_id} | {metric}: {float(val):.1f}% > {limit}%")


def handle_packet(data, addr):
    global total_packets
    try:
        payload   = json.loads(data.decode())
        node_id   = payload.get("node_id", addr[0])
        timestamp = payload.get("timestamp", datetime.now().isoformat())
        metrics   = payload.get("metrics", {})

        if not metrics:
            return

        with node_lock:
            node_data[node_id] = {"timestamp": timestamp, "metrics": metrics}

        with count_lock:
            total_packets += 1

        log(f"RECV | {node_id} | CPU: {metrics.get('cpu_percent','N/A')}% | RAM: {metrics.get('ram_percent','N/A')}% | Disk: {metrics.get('disk_percent','N/A')}%")
        check_thresholds(node_id, metrics)

    except Exception as e:
        log(f"Error from {addr}: {e}")


def print_summary():
    while True:
        time.sleep(15)
        pps = total_packets / max(1, int(time.time() - start_time))
        with node_lock:
            nodes = dict(node_data)
        log("=" * 55)
        log(f"SUMMARY | Nodes: {len(nodes)} | Packets: {total_packets} ({pps:.2f}/s) | Alerts: {total_alerts}")
        for nid, info in nodes.items():
            m = info["metrics"]
            log(f"  {nid} | CPU: {m.get('cpu_percent','N/A')}% | RAM: {m.get('ram_percent','N/A')}% | Disk: {m.get('disk_percent','N/A')}%")
        log("=" * 55)


def start_server():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((HOST, PORT))

    log(f"Server started on UDP {HOST}:{PORT}")
    threading.Thread(target=print_summary, daemon=True).start()

    while True:
        try:
            data, addr = sock.recvfrom(65535)
            threading.Thread(target=handle_packet, args=(data, addr), daemon=True).start()
        except KeyboardInterrupt:
            log("Server stopped.")
            break
        except Exception as e:
            log(f"Socket error: {e}")

    sock.close()


if __name__ == "__main__":
    start_server()
