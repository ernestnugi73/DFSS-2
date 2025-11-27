# debug_chunk_registration.py
import requests
import json

def debug_chunk_registration():
    """Debug why chunks aren't being registered in metadata"""
    
    print("=== Debugging Chunk Registration ===")
    
    # Test a simple upload to see what happens
    test_filename = "debug_chunk_test.txt"
    test_content = "This is a test file for chunk registration debugging"
    
    print(f"1. Testing upload of: {test_filename}")
    
    try:
        # Step 1: Upload file
        upload_response = requests.post(
            'http://localhost:5000/upload',
            json={
                'filename': test_filename,
                'size': len(test_content),
                'replication_factor': 2,
                'tags': ['debug', 'chunk_test']
            },
            timeout=30
        )
        
        if upload_response.status_code == 200:
            chunk_plan = upload_response.json()
            print(f"   ✅ Upload successful")
            print(f"   File ID: {chunk_plan.get('file_id')}")
            chunks = chunk_plan.get('chunks', [])
            print(f"   Chunks in plan: {len(chunks)}")
            
            if chunks:
                first_chunk = chunks[0]
                print(f"   First chunk: {first_chunk.get('chunk_id')}")
                print(f"   Target nodes: {first_chunk.get('nodes')}")
                
                # Step 2: Upload chunks to storage nodes
                print(f"\n2. Uploading chunks to storage nodes...")
                successful_uploads = 0
                
                for i, chunk_info in enumerate(chunks):
                    chunk_id = chunk_info['chunk_id']
                    nodes = chunk_info['nodes']
                    
                    # Simulate chunk data
                    chunk_data = test_content.encode('utf-8')
                    
                    for node in nodes:
                        node_url = f"http://localhost:{5000 + int(node.replace('node', ''))}"
                        print(f"   Uploading chunk {chunk_id} to {node_url}")
                        
                        try:
                            upload_resp = requests.post(
                                f"{node_url}/store",
                                headers={'X-Chunk-Id': chunk_id},
                                data=chunk_data,
                                timeout=10
                            )
                            
                            if upload_resp.status_code == 200:
                                successful_uploads += 1
                                print(f"     ✅ Upload successful")
                                
                                # Step 3: Notify metadata server
                                print(f"     Notifying metadata server...")
                                notify_response = requests.post(
                                    'http://localhost:5000/chunk_stored',
                                    json={
                                        'chunk_id': chunk_id,
                                        'node_id': node,
                                        'checksum': 'test_checksum_123'
                                    },
                                    timeout=5
                                )
                                
                                if notify_response.status_code == 200:
                                    print(f"     ✅ Metadata server notified")
                                else:
                                    print(f"     ❌ Notification failed: {notify_response.text}")
                            else:
                                print(f"     ❌ Upload failed: {upload_resp.text}")
                                
                        except Exception as e:
                            print(f"     ❌ Upload error: {e}")
                
                print(f"\n3. Verifying chunk registration...")
                
                # Check if file appears in list
                list_response = requests.get('http://localhost:5000/list', timeout=5)
                if list_response.status_code == 200:
                    files_data = list_response.json()
                    files = files_data.get('files', [])
                    
                    # Find our test file
                    test_file_info = None
                    for file_info in files:
                        if file_info['name'] == test_filename:
                            test_file_info = file_info
                            break
                    
                    if test_file_info:
                        print(f"   ✅ File found in system")
                        print(f"   File chunks in metadata: {test_file_info.get('chunks', 0)}")
                        
                        # Try to get download info
                        download_response = requests.get(f'http://localhost:5000/download/{test_filename}', timeout=5)
                        if download_response.status_code == 200:
                            download_info = download_response.json()
                            chunks_count = len(download_info.get('chunks', []))
                            print(f"   Chunks available for download: {chunks_count}")
                            
                            if chunks_count > 0:
                                print("   ✅ SUCCESS: Chunks properly registered!")
                            else:
                                print("   ❌ PROBLEM: Chunks not registered in metadata!")
                        else:
                            print(f"   ❌ Cannot get download info: {download_response.text}")
                    else:
                        print("   ❌ File not found in system list")
                        
                else:
                    print(f"   ❌ Cannot get file list: {list_response.text}")
                    
            else:
                print("   ❌ No chunks in upload plan")
                
        else:
            print(f"   ❌ Upload failed: {upload_response.text}")
            
    except Exception as e:
        print(f"   ❌ Error: {e}")
        import traceback
        traceback.print_exc()

def check_metadata_directly():
    """Check metadata store directly for chunk information"""
    print("\n=== Checking Metadata Store Directly ===")
    
    # Get list of files
    try:
        list_response = requests.get('http://localhost:5000/list', timeout=5)
        if list_response.status_code == 200:
            files_data = list_response.json()
            files = files_data.get('files', [])
            
            print(f"Total files: {len(files)}")
            
            # Check a few files for chunk details
            for file_info in files[:5]:
                filename = file_info['name']
                print(f"\nFile: {filename}")
                print(f"  Size: {file_info.get('size')} bytes")
                print(f"  Chunks in metadata: {file_info.get('chunks', 0)}")
                
                # Try to get detailed file metadata
                try:
                    # This might not be exposed, but let's try
                    download_response = requests.get(f'http://localhost:5000/download/{filename}', timeout=5)
                    if download_response.status_code == 200:
                        download_info = download_response.json()
                        chunks = download_info.get('chunks', [])
                        print(f"  Chunks for download: {len(chunks)}")
                        
                        if chunks:
                            first_chunk = chunks[0]
                            print(f"  First chunk ID: {first_chunk.get('chunk_id')}")
                            print(f"  First chunk nodes: {first_chunk.get('nodes')}")
                    else:
                        print(f"  Cannot get download info: {download_response.status_code}")
                        
                except Exception as e:
                    print(f"  Error getting details: {e}")
                    
    except Exception as e:
        print(f"Error: {e}")

def test_chunk_stored_endpoint():
    """Test the chunk_stored endpoint directly"""
    print("\n=== Testing chunk_stored Endpoint ===")
    
    test_chunk_id = "test_chunk_12345"
    test_node_id = "node1"
    
    try:
        response = requests.post(
            'http://localhost:5000/chunk_stored',
            json={
                'chunk_id': test_chunk_id,
                'node_id': test_node_id,
                'checksum': 'test_checksum'
            },
            timeout=5
        )
        
        print(f"chunk_stored endpoint response: {response.status_code}")
        if response.status_code == 200:
            print("✅ chunk_stored endpoint is working")
            print(f"Response: {response.json()}")
        else:
            print(f"❌ chunk_stored endpoint failed: {response.text}")
            
    except Exception as e:
        print(f"❌ Error testing chunk_stored: {e}")

if __name__ == '__main__':
    debug_chunk_registration()
    check_metadata_directly()
    test_chunk_stored_endpoint()