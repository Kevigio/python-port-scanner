# Simple Port Scanner

A simple Python port scanner that uses multithreading to check which ports are open on a target IP.

## Features

- Scans ports 1–1024 on a given target IP
- Multithreaded (100 threads) for faster scanning
- Displays the list of open ports after the scan completes

## Tech Stack

- Python 3
- Built-in libraries: `socket`, `threading`, `queue`, `sys`

## Usage

1. Make sure Python 3 is installed.
2. Clone this repository and navigate into the folder.
3. Run it from the terminal:

```bash
python main.py <target-ip>
```

Example:

```bash
python main.py 127.0.0.1
```

If no target IP is provided, the program will print usage instructions.

## How It Works

1. All ports from 1 to 1024 are added to a queue.
2. The program spawns 100 worker threads that pull ports from the queue and scan them in parallel.
3. Each thread attempts a TCP connection to the port. If the connection succeeds (result == 0), the port is marked as open.
4. Once all threads finish, the program prints the list of open ports found.

## Disclaimer

This tool is intended for educational purposes and personal network testing only. Do not use it to scan systems or networks you don't own or don't have explicit permission to test, as this may be illegal.

## License

Free to use and modify for learning purposes.