#!/usr/bin/env python3
import socket
import subprocess
import os

for host in ['rbu-ubuntu.rbru.ac.th', 'chewa.rbru.ac.th']:
    for port in [21, 22, 2222]:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(3)
        try:
            s.connect((host, port))
            print(f"OPEN: {host}:{port}")
        except Exception as e:
            print(f"CLOSED: {host}:{port} ({e})")
        finally:
            s.close()

