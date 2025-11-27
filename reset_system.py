import json
import os
import shutil

def reset_system():
    print("Resetting DFSS System...")
    print("=" * 50)
    
    # Reset metadata
    metadata_file = './storage/metadata/metadata.json'
    if os.path.exists(metadata_file):
        backup_file = metadata_file + '.backup'
        shutil.copy2(metadata_file, backup_file)
        print(f"✅ Backed up metadata to {backup_file}")
    
    fresh_metadata = {
        "files": {},
        "chunks": {},
        "nodes": {
            "node1": {"status": "active", "last_heartbeat": None, "chunks": []},
            "node2": {"status": "active", "last_heartbeat": None, "chunks": []},
            "node3": {"status": "active", "last_heartbeat": None, "chunks": []}
        },
        "next_chunk_id": 1
    }
    
    with open(metadata_file, 'w') as f:
        json.dump(fresh_metadata, f, indent=2)
    
    print("✅ Reset metadata to clean state")
    print("ℹ️  You'll need to restart the metadata server and re-upload files")
    print("ℹ️  But uploads should work now!")

if __name__ == '__main__':
    reset_system()