import os

def test_file_read():
    chunk_path = "storage/node3/chunks/chunk_test_file.txt_0"
    
    print(f"Testing file read: {chunk_path}")
    print(f"File exists: {os.path.exists(chunk_path)}")
    print(f"File size: {os.path.getsize(chunk_path)} bytes")
    
    if os.path.exists(chunk_path):
        try:
            with open(chunk_path, 'rb') as f:
                data = f.read()
            print(f"✓ Successfully read {len(data)} bytes")
            print(f"First 100 bytes: {data[:100]}")
        except Exception as e:
            print(f"✗ Error reading file: {e}")
    else:
        print("✗ File does not exist")

if __name__ == "__main__":
    test_file_read()