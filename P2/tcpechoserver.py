#!/usr/bin/env python3
import socket
import sys
import argparse
import threading

host = 'localhost'
data_payload = 2048
backlog = 5

def handle_client(client_socket, client_address):
    """Fungsi worker untuk menangani komunikasi dengan satu client secara mandiri (multi-thread)."""
    print(f"[+] Koneksi baru diterima dari {client_address}")
    try:
        while True:
            # Server menerima data dari client
            data = client_socket.recv(data_payload)
            if not data:
                # Jika data kosong, artinya client memutus koneksi
                print(f"[-] Client {client_address} memutuskan koneksi.")
                break
            message = data.decode('utf-8')
            print(f"[RECV] Dari {client_address}: {message}")
            
            # Server mengirim balik data (echo) ke client
            client_socket.sendall(data)
            print(f"[SENT] Mengembalikan {len(data)} bytes ke {client_address}")
    except Exception as e:
        print(f"[ERROR] Masalah pada handler client {client_address}: {e}")
    finally:
        # Memastikan socket client ditutup saat selesai
        client_socket.close()
        print(f"[CLOSED] Socket untuk {client_address} ditutup.\n")

def echo_server(port):
    """Fungsi utama untuk menjalankan TCP Echo Server."""
    # Membuat socket object dengan TCP
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Menghindari error "Address already in use" saat restart server
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    server_address = (host, port)
    print(f"=== Menjalankan Multi-Threaded TCP Echo Server di {host}:{port} ===")
    
    # Bind the socket
    sock.bind(server_address)
    # Listen for incoming connections
    sock.listen(backlog)
    print("Menunggu koneksi dari client...")
    
    try:
        while True:
            # Menunggu koneksi dari client (blocking)
            client, address = sock.accept()
            # Buat thread baru untuk menangani client yang baru terhubung
            client_thread = threading.Thread(
                target=handle_client,
                args=(client, address),
                daemon=True # Daemon thread akan otomatis mati jika main program berhenti
            )
            client_thread.start()
            # Menampilkan jumlah thread aktif (termasuk main thread)
            print(f"[INFO] Thread aktif melayani client: {threading.active_count() - 1}")
    except KeyboardInterrupt:
        print("\n[STOP] Mematikan server...")
    finally:
        sock.close()
        print("[CLOSED] Server socket ditutup.")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Multi-Threaded TCP Echo Server')
    parser.add_argument('--port', action="store", dest="port", type=int, required=True)
    given_args = parser.parse_args()
    port = given_args.port
    echo_server(port)