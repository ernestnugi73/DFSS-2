import requests
import time

def force_register():
    print("Force registering nodes with metadata server...")
    
    nodes = [
        {"node_id": "node1", "port": 5001},
        {"node_id": "node2", "port": 5002},
        {"node_id": "node3", "port": 5003}
    ]
    
    for node in nodes:
        print(f"Registering {node['node_id']}...")
        heartbeat_data = {
            "node_id": node["node_id"],
            "available_space": 10737418240,  # 10GB
            "chunks": ["manual_chunk_1", "manual_chunk_2"],
            "status": "active"
        }
        
        try:
            response = requests.post(
                "http://localhost:5000/heartbeat",
                json=heartbeat_data,
                timeout=10
            )
            print(f"  Response: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"  Error: {e}")
    
    # Check status
    time.sleep(2)
    print("\nChecking system status...")
    try:
        response = requests.get("http://localhost:5000/status")
        status = response.json()
        print(f"Active nodes: {status['active_nodes']}")
        print(f"Total nodes: {status['total_nodes']}")
        print(f"Total files: {status['total_files']}")
    except Exception as e:
        print(f"Status check error: {e}")

if __name__ == "__main__":
    force_register()
