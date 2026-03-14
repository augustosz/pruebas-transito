#!/usr/bin/env python3
"""
Servidor local — Examen de Tránsito Moto 110 (Entre Ríos / Santa Fe)
Uso: python3 server.py [puerto]
Por defecto corre en http://localhost:8080
"""

import http.server
import socketserver
import webbrowser
import sys
import os
import socket

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080

# Ir al directorio donde está el script
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        # Log limpio
        print(f"  {self.address_string()} — {args[0]} {args[1]}")

def _get_lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except OSError:
        return None
    finally:
        try:
            s.close()
        except Exception:
            pass

print("=" * 50)
print("  🏍️  EXAMEN DE TRÁNSITO — Moto 110 ER/SF")
print("=" * 50)
lan_ip = _get_lan_ip()
print(f"  URL (PC):  http://localhost:{PORT}")
if lan_ip:
    print(f"  URL (LAN): http://{lan_ip}:{PORT}")
print(f"  Dir: {os.getcwd()}")
print("  Ctrl+C para detener\n")

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

with ReusableTCPServer(("0.0.0.0", PORT), Handler) as httpd:
    webbrowser.open(f"http://localhost:{PORT}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n  Servidor detenido.")
