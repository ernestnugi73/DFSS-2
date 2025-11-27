"""
Fresh startup script with clean metadata
"""
import subprocess
import os
import time
import sys

def clean_metadata():
    """Remove old metadata to start fresh"""
    metadata_file = "./storage/metadata/metadata.json"
    if os.path.exists(metadata_file):
        os.remove(metadata_file)
        print("✓ Cleared old metadata")
    else:
        print("✓ No old metadata found")

def start_metadata_server():
    """Start the metadata server"""
    print("Starting Metadata Server...")
    try:
        subprocess.Popen([
            sys.executable, '-m', 'src.metadata_server.server',
            '--port', '5000'
        ])
        print("✓ Metadata Server started on http://localhost:5000")
        return True
    except Exception as e:
        print(f"✗ Failed to start metadata server: {e}")
        return False

def start_storage_node(node_id, port):
    """Start a storage node"""
    print(f"Starting Storage Node {node_id}...")
    try:
        storage_path = f"./storage/{node_id}"
        os.makedirs(storage_path, exist_ok=True)
        
        subprocess.Popen([
            sys.executable, '-m', 'src.storage_node.node',
            '--node-id', node_id,
            '--metadata-url', 'http://localhost:5000',
            '--storage-path', storage_path,
            '--port', str(port)
        ])
        print(f"✓ Storage Node {node_id} started on http://localhost:{port}")
        return True
    except Exception as e:
        print(f"✗ Failed to start storage node {node_id}: {e}")
        return False

def main():
    """Main startup function"""
    print("Starting Fresh Distributed File Storage System...")
    print("=" * 50)
    
    # Clean old metadata
    clean_metadata()
    
    # Create storage directories
    os.makedirs('./storage/metadata', exist_ok=True)
    
    # Start metadata server
    if not start_metadata_server():
        return
    
    # Wait for metadata server to start
    time.sleep(3)
    
    # Start storage nodes
    nodes = [
        ('node1', 5001),
        ('node2', 5002),
        ('node3', 5003)
    ]
    
    for node_id, port in nodes:
        start_storage_node(node_id, port)
        time.sleep(2)  # Give each node time to start
    
    print("\n" + "=" * 50)
    print("Fresh system started successfully!")
    print("Services:")
    print("  ✓ Metadata Server: http://localhost:5000")
    print("  ✓ Storage Node 1:  http://localhost:5001")
    print("  ✓ Storage Node 2:  http://localhost:5002")
    print("  ✓ Storage Node 3:  http://localhost:5003")
    print("\nUsage examples:")
    print("  python -m src.client.cli upload test.txt")
    print("  python -m src.client.cli list")
    print("  python -m src.client.cli status")
    print("\nPress Ctrl+C to stop all services")

if __name__ == '__main__':
    main()