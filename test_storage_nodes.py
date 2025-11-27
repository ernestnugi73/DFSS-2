import requests
import json

def test_storage_node_operations(node_url, node_id):
    """Test basic operations on a storage node"""
    print(f"\nTesting {node_id} at {node_url}")
    print("-" * 30)
    
    try:
        # Test health endpoint
        health_response = requests.get(f"{node_url}/health", timeout=5)
        print(f"Health: HTTP {health_response.status_code}")
        if health_response.status_code == 200:
            print(f"  Status: {health_response.json()}")
        
        # Test storing a chunk
        test_chunk_id = f"test_chunk_{node_id}"
        test_data = b"This is test chunk data for storage node verification"
        
        store_response = requests.post(
            f"{node_url}/chunk/{test_chunk_id}",
            data=test_data,
            headers={'Content-Type': 'application/octet-stream'},
            timeout=10
        )
        print(f"Store chunk: HTTP {store_response.status_code}")
        if store_response.status_code == 200:
            print("  ✓ Chunk stored successfully")
        else:
            print(f"  ✗ Store failed: {store_response.text}")
        
        # Test chunk_exists endpoint
        exists_response = requests.get(f"{node_url}/chunk_exists/{test_chunk_id}", timeout=5)
        print(f"Chunk exists: HTTP {exists_response.status_code}")
        if exists_response.status_code == 200:
            exists_data = exists_response.json()
            print(f"  Exists: {exists_data.get('exists', 'unknown')}")
        
        # Test retrieving the chunk
        retrieve_response = requests.get(f"{node_url}/chunk/{test_chunk_id}", timeout=5)
        print(f"Retrieve chunk: HTTP {retrieve_response.status_code}")
        if retrieve_response.status_code == 200:
            print("  ✓ Chunk retrieved successfully")
        
        # Clean up: delete the test chunk
        delete_response = requests.delete(f"{node_url}/chunk/{test_chunk_id}", timeout=5)
        print(f"Delete chunk: HTTP {delete_response.status_code}")
        if delete_response.status_code == 200:
            print("  ✓ Test chunk cleaned up")
            
    except Exception as e:
        print(f"  ✗ Error: {e}")

def main():
    print("Testing Storage Node Operations")
    print("=" * 50)
    
    nodes = [
        ("http://localhost:5001", "node1"),
        ("http://localhost:5002", "node2"), 
        ("http://localhost:5003", "node3")
    ]
    
    for node_url, node_id in nodes:
        test_storage_node_operations(node_url, node_id)

if __name__ == '__main__':
    main()