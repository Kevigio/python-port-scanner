import socket
import threading
from queue import Queue
import sys

# Configuration
target = "127.0.0.1"  # Default to localhost
queue = Queue()
open_ports = []

def port_scan(port):
    """Function to check if a port is open."""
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
    """Worker thread to fetch ports from the queue and perform the scan."""
    while not queue.empty():
        port = queue.get()
        port_scan(port)
        queue.task_done()

def main():
    global target
    
    # Get target IP from command line arguments
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        print("Usage: python main.py <target-ip>")
        return

    print(f"Scanning target: {target}")

    # Fill the queue with ports to scan (e.g., 1-1024)
    for port in range(1, 1025):
        queue.put(port)

    # Spawn threads
    thread_list = []
    for _ in range(100):  # Use 100 threads for efficiency
        thread = threading.Thread(target=worker)
        thread_list.append(thread)
        thread.start()

    for thread in thread_list:
        thread.join()

    # Display results
    print("\nScan completed!")
    if open_ports:
        print(f"Open ports: {sorted(open_ports)}")
    else:
        print("No open ports found.")

if __name__ == "__main__":
    main()