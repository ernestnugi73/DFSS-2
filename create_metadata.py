import json
import os

def create_metadata():
    metadata_dir = "storage/metadata"
    metadata_file = os.path.join(metadata_dir, "metadata.json")
    
    print(f"Creating metadata file: {metadata_file}")
    
    # Create initial data structure
    initial_data = {
        "files": {},
        "chunks": {},
        "nodes": {},
        "last_updated": "2025-11-14T16:00:00"
    }
    
    try:
        with open(metadata_file, 'w') as f:
            json.dump(initial_data, f, indent=2)
        
        print(" Metadata file created successfully!")
        
        # Verify it was created
        if os.path.exists(metadata_file):
            print(f" File exists: {os.path.exists(metadata_file)}")
            print(f" File size: {os.path.getsize(metadata_file)} bytes")
        else:
            print(" File was not created")
            
    except Exception as e:
        print(f" Error creating metadata file: {e}")

if __name__ == "__main__":
    create_metadata()
