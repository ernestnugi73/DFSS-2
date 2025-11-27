import requests
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.client.file_handler import FileHandler
from src.common.utils import setup_logger, calculate_checksum

def debug_upload_process():
    """Debug the complete upload process"""
    logger = setup_logger("DebugUpload")
    
    # Test file
    test_file = "test_small_file.txt"
    
    # Create a small test file
    with open(test_file, 'w') as f:
        f.write("This is a test file for debugging upload process")
    
    file_size = os.path.getsize(test_file)
    print(f"=== Debugging Upload Process ===")
    print(f"File: {test_file}")
    print(f"Size: {file_size} bytes")
    
    # Step 1: Request chunk plan from metadata server
    print("\n1. Requesting chunk plan...")
    try:
        response = requests.post(
            'http://localhost:5000/upload',
            json={
                'filename': test_file,
                'size': file_size,
                'replication_factor': 2,
                'tags': ['debug']
            },
            timeout=30
        )
        
        print(f"   Status: {response.status_code}")
        
        if response.status_code == 200:
            chunk_plan = response.json()
            print(f"   ✅ Chunk plan received")
            print(f"   File ID: {chunk_plan.get('file_id')}")
            print(f"   Chunks: {len(chunk_plan.get('chunks', []))}")
            
            # Step 2: Check chunk plan structure
            chunks = chunk_plan.get('chunks', [])
            if chunks:
                first_chunk = chunks[0]
                print(f"   First chunk: {first_chunk.get('chunk_id')}")
                print(f"   Nodes assigned: {first_chunk.get('nodes', [])}")
            else:
                print("   ❌ No chunks in plan")
                return
                
            # Step 3: Chunk the file locally
            print("\n2. Chunking file locally...")
            file_handler = FileHandler()
            local_chunks = file_handler.chunk_file(test_file)
            print(f"   Local chunks created: {len(local_chunks)}")
            
            # Step 4: Upload chunks to nodes
            print("\n3. Uploading chunks to nodes...")
            successful_uploads = 0
            
            for i, plan in enumerate(chunks):
                chunk_id = plan['chunk_id']
                nodes = plan.get('nodes', [])
                
                print(f"   Chunk {i+1}: {chunk_id}")
                print(f"     Nodes: {nodes}")
                
                if i < len(local_chunks):
                    chunk_data = local_chunks[i].get('data') if isinstance(local_chunks[i], dict) else local_chunks[i]
                    
                    for node_info in nodes:
                        node_url = f"http://localhost:{5000 + int(node_info.replace('node', ''))}" if node_info.startswith('node') else node_info
                        
                        print(f"     Uploading to: {node_url}")
                        try:
                            # Test if node is reachable
                            health_response = requests.get(f"{node_url}/health", timeout=5)
                            print(f"       Node health: {health_response.status_code}")
                            
                            # Upload chunk
                            headers = {'X-Chunk-Id': chunk_id}
                            upload_response = requests.post(
                                f"{node_url}/store",
                                headers=headers,
                                data=chunk_data,
                                timeout=30
                            )
                            
                            print(f"       Upload response: {upload_response.status_code}")
                            
                            if upload_response.status_code == 200:
                                successful_uploads += 1
                                print(f"       ✅ Upload successful")
                                
                                # Notify metadata server
                                try:
                                    requests.post(
                                        'http://localhost:5000/chunk_stored',
                                        json={
                                            'chunk_id': chunk_id,
                                            'checksum': calculate_checksum(chunk_data),
                                            'node_id': node_info
                                        },
                                        timeout=5
                                    )
                                    print(f"       ✅ Notified metadata server")
                                except Exception as e:
                                    print(f"       ⚠ Could not notify metadata server: {e}")
                            else:
                                print(f"       ❌ Upload failed: {upload_response.text}")
                                
                        except requests.exceptions.ConnectionError:
                            print(f"       ❌ Cannot connect to node")
                        except requests.exceptions.Timeout:
                            print(f"       ❌ Node timeout")
                        except Exception as e:
                            print(f"       ❌ Error: {e}")
                else:
                    print(f"     ❌ No local chunk data for index {i}")
            
            print(f"\n=== Upload Summary ===")
            print(f"Total chunks: {len(chunks)}")
            print(f"Successful uploads: {successful_uploads}")
            
        else:
            print(f"   ❌ Failed to get chunk plan: {response.text}")
            
    except Exception as e:
        print(f"   ❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    # Cleanup
    if os.path.exists(test_file):
        os.remove(test_file)

if __name__ == '__main__':
    debug_upload_process()