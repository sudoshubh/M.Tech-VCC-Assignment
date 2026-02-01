import socket

def start_server():
    # Create a socket object
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Get local machine name
    host = '0.0.0.0'  # Listen on all interfaces
    port = 12345      # Choose any port number (make sure it's open in firewall)
    
    # Bind to the port
    server_socket.bind((host, port))
    
    # Queue up to 5 requests
    server_socket.listen(5)
    
    print(f"Server listening on port {port}...")
    
    while True:
        # Establish connection
        client_socket, addr = server_socket.accept()
        print(f"Got connection from {addr}")
        
        # Receive data from client
        data = client_socket.recv(1024).decode('utf-8')
        print(f"Client says: {data}")
        
        # Send response
        response = "Hi from server!"
        client_socket.send(response.encode('utf-8'))
        
        # Close the connection
        client_socket.close()

if __name__ == "__main__":
    start_server()