#!/usr/bin/env python3
"""
Enhanced DFSS - Main Application Runner
"""
import os
import sys
import threading
import time
from pathlib import Path

# Add the src directory to Python path
current_dir = Path(__file__).parent
src_dir = current_dir / "src"
sys.path.insert(0, str(src_dir))

def start_metadata_server():
    """Start the metadata server"""
    try:
        from metadata_server.server import MetadataServer
        server = MetadataServer(host='localhost', port=5000)
        print("Starting Metadata Server...")
        server.run()
    except Exception as e:
        print(f"Error starting metadata server: {e}")
        import traceback
        traceback.print_exc()

def start_storage_node(node_id, port, storage_path):
    """Start a storage node"""
    try:
        from storage_node.node import StorageNode
        node = StorageNode(
            node_id=node_id,
            metadata_server_url="http://localhost:5000",
            storage_path=storage_path,
            host='localhost',
            port=port
        )
        print(f"Starting Storage Node {node_id}...")
        node.run()
    except Exception as e:
        print(f"Error starting storage node {node_id}: {e}")
        import traceback
        traceback.print_exc()

def start_frontend():
    """Start the frontend web interface"""
    try:
        from frontend.app import EnhancedFrontend
        frontend = EnhancedFrontend(host='localhost', port=8000)
        print("Starting Frontend Web Interface...")
        frontend.run()
    except Exception as e:
        print(f"Error starting frontend: {e}")
        import traceback
        traceback.print_exc()

def setup_directories():
    """Create necessary directories"""
    directories = [
        "storage/metadata",
        "storage/node1/chunks",
        "storage/node1/versions",
        "storage/node2/chunks", 
        "storage/node2/versions",
        "storage/node3/chunks",
        "storage/node3/versions",
        "storage/backups",
        "logs"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Created directory: {directory}")

def main():
    """Main entry point for the enhanced DFSS system"""
    print("=" * 60)
    print("Enhanced Distributed File Storage System (DFSS)")
    print("Version 2.0 - Starting Services...")
    print("=" * 60)
    
    # Setup directories
    setup_directories()
    
    # Give metadata server a head start
    print("Starting metadata server first...")
    metadata_thread = threading.Thread(target=start_metadata_server, daemon=True)
    metadata_thread.start()
    
    # Wait a bit for metadata server to initialize
    time.sleep(3)
    
    # Start storage nodes
    print("Starting storage nodes...")
    storage_nodes = [
        ("node1", 5001, "storage/node1"),
        ("node2", 5002, "storage/node2"), 
        ("node3", 5003, "storage/node3")
    ]
    
    storage_threads = []
    for node_id, port, storage_path in storage_nodes:
        node_thread = threading.Thread(
            target=start_storage_node, 
            args=(node_id, port, storage_path),
            daemon=True
        )
        node_thread.start()
        storage_threads.append(node_thread)
        time.sleep(1)  # Stagger startup
    
    # Start frontend
    print("Starting frontend web interface...")
    frontend_thread = threading.Thread(target=start_frontend, daemon=True)
    frontend_thread.start()
    
    print("\nAll services starting...")
    print("Metadata Server: http://localhost:5000")
    print("Storage Nodes: node1:5001, node2:5002, node3:5003") 
    print("Web Interface: http://localhost:8000")
    print("\nPress Ctrl+C to stop all services")
    
    try:
        # Keep main thread alive
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down Enhanced DFSS...")
        sys.exit(0)

if __name__ == "__main__":
    main()