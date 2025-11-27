import requests
import json
import os
import time

def diagnose_issue():
    print("Diagnosing DFSS Upload Issue...")
    print("=" * 50)
    
    # Check metadata file
    metadata_file = './storage/metadata/metadata.json'
    if os.path.exists(metadata_file):
        with open(metadata_file, 'r') as f:
            metadata = json.load(f)
        
        print(f"Metadata stats:")
        print(f"  - Files: {len(metadata.get('files', {}))}")
        print(f"  - Chunks: {len(metadata.get('chunks', {}))}")
        print(f"  - Nodes: {len(metadata.get('nodes', {}))}")
    else:
        print("❌ Metadata file not found!")
        return False
    
    # Check if nodes are registered in metadata
    nodes_in_metadata = metadata.get('nodes', {})
    expected_nodes = ['node1', 'node2', 'node3']
    
    for node_id in expected_nodes:
        if node_id in nodes_in_metadata:
            status = nodes_in_metadata[node_id].get('status', 'unknown')
            print(f"✅ {node_id} in metadata: {status}")
        else:
            print(f"❌ {node_id} NOT in metadata")
    
    return True

def fix_metadata():
    print("\nFixing metadata...")
    print("=" * 50)
    
    metadata_file = './storage/metadata/metadata.json'
    
    if not os.path.exists(metadata_file):
        print("❌ Metadata file doesn't exist")
        return False
    
    # Create backup
    backup_file = metadata_file + '.backup'
    import shutil
    shutil.copy2(metadata_file, backup_file)
    print(f"✅ Created backup: {backup_file}")
    
    try:
        with open(metadata_file, 'r') as f:
            metadata = json.load(f)
        
        # Ensure basic structure exists
        if 'files' not in metadata:
            metadata['files'] = {}
        if 'chunks' not in metadata:
            metadata['chunks'] = {}
        if 'nodes' not in metadata:
            metadata['nodes'] = {}
        if 'next_chunk_id' not in metadata:
            metadata['next_chunk_id'] = 1
        
        # Ensure all nodes are present and active
        expected_nodes = {
            "node1": {"status": "active", "last_heartbeat": None, "chunks": []},
            "node2": {"status": "active", "last_heartbeat": None, "chunks": []},
            "node3": {"status": "active", "last_heartbeat": None, "chunks": []}
        }
        
        for node_id, node_data in expected_nodes.items():
            if node_id not in metadata['nodes']:
                metadata['nodes'][node_id] = node_data
                print(f"✅ Added missing node: {node_id}")
        
        # Save fixed metadata
        with open(metadata_file, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print("✅ Fixed metadata structure")
        return True
        
    except Exception as e:
        print(f"❌ Error fixing metadata: {e}")
        return False

def test_fix():
    print("\nTesting fix...")
    print("=" * 50)
    
    time.sleep(2)  # Give services time to reload metadata
    
    # Create a small test file
    test_filename = "test_fix_upload.txt"
    test_content = "Testing upload after metadata fix"
    
    with open(test_filename, 'w') as f:
        f.write(test_content)
    
    try:
        with open(test_filename, 'rb') as f:
            files = {'file': (test_filename, f, 'text/plain')}
            response = requests.post(
                "http://localhost:5000/upload",
                files=files,
                timeout=30
            )
        
        print(f"Upload test result: HTTP {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("🎉 UPLOAD FIXED! The frontend should work now.")
        else:
            print("❌ Upload still failing. Check metadata server logs.")
            
    except Exception as e:
        print(f"❌ Upload test error: {e}")
    
    finally:
        if os.path.exists(test_filename):
            os.remove(test_filename)

if __name__ == '__main__':
    if diagnose_issue():
        if fix_metadata():
            test_fix()