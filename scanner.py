import socket
import threading
import argparse
from queue import Queue

# Configuration
queue = Queue()
open_ports = []

def port_scan(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        if result == 0:
            open_ports.append(port)
        sock.close()
    except:
        pass

def worker():
    while not queue.empty():
        port = queue.get()
        port_scan(args.target, port)
        queue.task_done()

if __name__ == "__main__":
    # Setup argument parser
    parser = argparse.ArgumentParser(description="Multi-threaded Port Scanner")
    parser.add_argument("-t", "--target", required=True, help="Target IP address to scan")
    args = parser.parse_args()

    print(f"[*] Starting scan on target: {args.target}")

    # Queue ports 1 to 1024
    for port in range(1, 1025):
        queue.put(port)

    # Initialize threads
    thread_list = []
    for _ in range(100):
        thread = threading.Thread(target=worker)
        thread_list.append(thread)

    for thread in thread_list:
        thread.start()

    for thread in thread_list:
        thread.join()

    print("[*] Scanning completed!")
    print(f"[*] Open ports: {sorted(open_ports)}")