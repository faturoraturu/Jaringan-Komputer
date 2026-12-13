#!/usr/bin/env python3
import socket
import sys
import argparse

host = 'localhost'

def echo_client(port):
    """Fungsi utama TCP Echo Client interaktif."""
    # Membuat socket object dengan TCP
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_address = (host, port)
    print(f"Connecting to {host} port {port}...")
    
    try:
        # Mengawali koneksi 3-way handshake dengan server
        sock.connect(server_address)
        print("Terhubung ke server! Ketik pesan Anda (ketik 'exit' atau 'quit' untuk keluar).\n")
        
        while True:
            # Membaca inputan pesan dari keyboard
            message = input("Client > ")
            if not message:
                continue
            
            # Jika user mengetik exit/quit, akhiri loop
            if message.lower() in ['exit', 'quit']:
                print("Mengakhiri sesi komunikasi...")
                break
            
            # Mengirim data ke server
            sock.sendall(message.encode('utf-8'))
            
            # Menerima balasan (echo) dari server
            amount_received = 0
            amount_expected = len(message.encode('utf-8'))
            full_response = bytearray()
            
            # Buffer reception loop
            while amount_received < amount_expected:
                data = sock.recv(16)
                if not data:
                    break
                amount_received += len(data)
                full_response.extend(data)
                
            print(f"Server Echo > {full_response.decode('utf-8')}\n")
            
    except socket.error as e:
        print(f"Socket error: {str(e)}")
    except Exception as e:
        print(f"Other exception: {str(e)}")
    finally:
        print("Closing connection to the server...")
        sock.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='TCP Echo Client Interaktif')
    parser.add_argument('--port', action="store", dest="port", type=int, required=True)
    given_args = parser.parse_args()
    port = given_args.port
    echo_client(port)