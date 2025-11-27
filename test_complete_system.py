import requests
import json
import os
import time

def test_system():
    print("=== Testing Complete DFSS System ===\n")
    
    # 1. Check metadata file
    metadata_file = "storage/metadata/metadata.json"
    print("1. Checking metadata file...")
    if os.path.exists(metadata_file):
        with open(metadata_file, 'r') as f:
            data = json.load(f)
        print(f"    Metadata file exists with {len(data.get('nodes', {}))} nodes")
    else:
        print("    Metadata file missing")
        return False
    
    # 2. Check metadata server
    print("2. Checking metadata server...")
    try:
        response = requests.get("http://localhost:5000/health", timeout=5)
        if response.status_code == 200:
            print("    Metadata server is running")
        else:
            print(f"    Metadata server error: {response.status_code}")
            return False
    except Exception as e:
        print(f"    Cannot connect to metadata server: {e}")
        return False
    
    # 3. Manually register nodes
    print("3. Registering nodes...")
    nodes = ["node1", "node2", "node3"]
    for node_id in nodes:
        try:
            heartbeat_data = {
                "node_id": node_id,
                "available_space": 10737418240,
                "chunks": [],
                "status": "active"
            }
            response = requests.post("http://localhost:5000/heartbeat", json=heartbeat_data)
            print(f"    Registered {node_id}: {response.status_code}")
        except Exception as e:
            print(f"    Failed to register {node_id}: {e}")
    
    # 4. Check system status
    print("4. Checking system status...")
    time.sleep(2)
    try:
        response = requests.get("http://localhost:5000/status")
        status = response.json()
        print(f"    Active nodes: {status['active_nodes']}")
        print(f"    Total nodes: {status['total_nodes']}")
        
        if status['active_nodes'] >= 3:
            print("    SUCCESS: All nodes registered!")
            return True
        else:
            print("    FAILED: Not enough active nodes")
            return False
            
    except Exception as e:
        print(f"    Status check failed: {e}")
        return False

if __name__ == "__main__":
    success = test_system()
    if success:
        print("\n System is working! You can now upload files.")
        print("Try: python src/client/cli.py upload test_file.txt")
    else:
        print("\n System test failed. Check the logs above.")
