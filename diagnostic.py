# =============================================================================
# File: diagnostic.py - DFSS System Diagnostic Tool
# =============================================================================

import os
import sys
import json
import requests

def print_header(text):
    print("\n" + "="*80)
    print(f"  {text}")
    print("="*80)

def check_metadata_server():
    """Check metadata server status"""
    print_header("METADATA SERVER CHECK")
    try:
        response = requests.get("http://localhost:5000/health", timeout=2)
        if response.status_code == 200:
            print("✓ Metadata server is running")
            
            # Check status
            status_response = requests.get("http://localhost:5000/status", timeout=2)
            if status_response.status_code == 200:
                status = status_response.json()
                print(f"✓ Active nodes: {status['active_nodes']}/{status['total_nodes']}")
                print(f"✓ Total files: {status['total_files']}")
                print(f"✓ Total chunks: {status['total_chunks']}")
                
                # Show node details
                print("\nNode Details:")
                for node in status.get('nodes', []):
                    print(f"  - {node['node_id']}: {node['status']} ({len(node.get('chunks', []))} chunks)")
            return True
    except Exception as e:
        print(f"✗ Metadata server error: {str(e)}")
        return False

def check_storage_nodes():
    """Check storage node status"""
    print_header("STORAGE NODES CHECK")
    nodes = [
        ("node1", 5001),
        ("node2", 5002),
        ("node3", 5003)
    ]
    
    active_nodes = 0
    for node_id, port in nodes:
        try:
            response = requests.get(f"http://localhost:{port}/health", timeout=2)
            if response.status_code == 200:
                health = response.json()
                print(f"✓ {node_id} (port {port}): {health.get('chunks_stored', 0)} chunks stored")
                active_nodes += 1
        except Exception as e:
            print(f"✗ {node_id} (port {port}): Not responding - {str(e)}")
    
    return active_nodes >= 3

def check_storage_files():
    """Check what files are actually stored"""
    print_header("STORAGE FILES CHECK")
    
    storage_dirs = ['./storage/node1', './storage/node2', './storage/node3']
    
    for storage_dir in storage_dirs:
        chunks_dir = os.path.join(storage_dir, 'chunks')
        if os.path.exists(chunks_dir):
            chunks = os.listdir(chunks_dir)
            print(f"\n{storage_dir}:")
            if chunks:
                for chunk in chunks:
                    chunk_path = os.path.join(chunks_dir, chunk)
                    size = os.path.getsize(chunk_path)
                    print(f"  - {chunk} ({size} bytes)")
            else:
                print(f"  (no chunks)")
        else:
            print(f"\n{storage_dir}: Directory doesn't exist")

def check_metadata_files():
    """Check metadata database"""
    print_header("METADATA DATABASE CHECK")
    
    metadata_file = './storage/metadata/metadata.json'
    if os.path.exists(metadata_file):
        with open(metadata_file, 'r') as f:
            metadata = json.load(f)
        
        print(f"\nFiles in metadata: {len(metadata.get('files', {}))}")
        for filename, filedata in metadata.get('files', {}).items():
            print(f"\n  File: {filename}")
            print(f"    Size: {filedata['size']} bytes")
            print(f"    Chunks: {len(filedata['chunks'])}")
            print(f"    Chunk IDs: {', '.join(filedata['chunks'])}")
        
        print(f"\n\nChunks in metadata: {len(metadata.get('chunks', {}))}")
        for chunk_id, chunkdata in metadata.get('chunks', {}).items():
            print(f"\n  Chunk: {chunk_id}")
            print(f"    Size: {chunkdata['size']} bytes")
            print(f"    Replicas: {', '.join(chunkdata['replicas'])}")
            print(f"    Checksum: {chunkdata.get('checksum', 'None')}")
    else:
        print(f"✗ Metadata file not found at {metadata_file}")

def test_chunk_retrieval():
    """Test retrieving a specific chunk"""
    print_header("CHUNK RETRIEVAL TEST")
    
    # First, get list of files
    try:
        response = requests.get("http://localhost:5000/list", timeout=2)
        if response.status_code == 200:
            files = response.json().get('files', [])
            if not files:
                print("No files to test")
                return
            
            # Get first file's chunks
            test_file = files[0]['name']
            print(f"\nTesting file: {test_file}")
            
            dl_response = requests.get(f"http://localhost:5000/download/{test_file}", timeout=2)
            if dl_response.status_code == 200:
                file_info = dl_response.json()
                
                for chunk_info in file_info['chunks']:
                    chunk_id = chunk_info['chunk_id']
                    print(f"\nTesting chunk: {chunk_id}")
                    
                    for node_info in chunk_info['nodes']:
                        node_url = node_info['url']
                        print(f"  Trying {node_url}...")
                        
                        try:
                            chunk_response = requests.get(
                                f"{node_url}/retrieve/{chunk_id}",
                                timeout=2
                            )
                            if chunk_response.status_code == 200:
                                print(f"    ✓ Success! Got {len(chunk_response.content)} bytes")
                            else:
                                print(f"    ✗ Failed: {chunk_response.status_code}")
                                try:
                                    error = chunk_response.json()
                                    print(f"       Error: {error}")
                                except:
                                    print(f"       Response: {chunk_response.text[:200]}")
                        except Exception as e:
                            print(f"    ✗ Exception: {str(e)}")
    except Exception as e:
        print(f"✗ Test failed: {str(e)}")

def fix_permissions():
    """Fix file permissions if needed"""
    print_header("FIXING PERMISSIONS")
    
    storage_dirs = ['./storage/node1', './storage/node2', './storage/node3', './storage/metadata']
    
    for storage_dir in storage_dirs:
        if os.path.exists(storage_dir):
            try:
                # Make sure directory is writable
                os.chmod(storage_dir, 0o755)
                
                # Fix chunks directory
                chunks_dir = os.path.join(storage_dir, 'chunks')
                if os.path.exists(chunks_dir):
                    os.chmod(chunks_dir, 0o755)
                    
                    # Fix individual chunk files
                    for chunk in os.listdir(chunks_dir):
                        chunk_path = os.path.join(chunks_dir, chunk)
                        os.chmod(chunk_path, 0o644)
                
                print(f"✓ Fixed permissions for {storage_dir}")
            except Exception as e:
                print(f"✗ Could not fix {storage_dir}: {str(e)}")

def main():
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                           ║
║              DISTRIBUTED FILE STORAGE SYSTEM - DIAGNOSTICS                ║
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
    """)
    
    # Run all checks
    check_metadata_server()
    check_storage_nodes()
    check_storage_files()
    check_metadata_files()
    test_chunk_retrieval()
    
    print("\n")
    print("="*80)
    print("  DIAGNOSTIC COMPLETE")
    print("="*80)
    print("\nCommon Issues:")
    print("  1. If nodes are not responding: Restart them")
    print("  2. If chunks missing: Check storage directory permissions")
    print("  3. If 500 errors: Check node logs for detailed error messages")
    print("  4. If metadata mismatch: Delete metadata.json and re-upload files")
    print("\nTo fix permissions, run:")
    print("  python diagnostic.py --fix-permissions")
    print("="*80)

if __name__ == '__main__':
    if '--fix-permissions' in sys.argv:
        fix_permissions()
    else:
        main()


# =============================================================================
# File: quick_test.py - Quick Upload/Download Test
# =============================================================================

"""
Quick test script to verify upload/download functionality
"""

import os
import sys
import time
import tempfile
import subprocess

def run_command(cmd):
    """Run a command and return output"""
    print(f"\n→ {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(result.stderr)
    return result.returncode == 0

def main():
    print("="*80)
    print("  DFSS QUICK TEST")
    print("="*80)
    
    # Create test file
    test_file = "quick_test.txt"
    test_content = "Hello DFSS! This is a quick test file."
    
    print(f"\n1. Creating test file: {test_file}")
    with open(test_file, 'w') as f:
        f.write(test_content)
    print(f"   ✓ Created with content: {test_content}")
    
    # Check system status
    print("\n2. Checking system status...")
    if not run_command("python src/client/cli.py status"):
        print("   ✗ System not responding properly")
        return False
    
    # Upload file
    print("\n3. Uploading file...")
    if not run_command(f"python src/client/cli.py upload {test_file}"):
        print("   ✗ Upload failed")
        return False
    print("   ✓ Upload successful")
    
    # List files
    print("\n4. Listing files...")
    run_command("python src/client/cli.py list")
    
    # Download file
    print("\n5. Downloading file...")
    download_file = "quick_test_downloaded.txt"
    if not run_command(f"python src/client/cli.py download {test_file} {download_file}"):
        print("   ✗ Download failed")
        return False
    print("   ✓ Download successful")
    
    # Verify content
    print("\n6. Verifying content...")
    if os.path.exists(download_file):
        with open(download_file, 'r') as f:
            downloaded_content = f.read()
        
        if downloaded_content == test_content:
            print(f"   ✓ Content matches!")
            print(f"     Original:   '{test_content}'")
            print(f"     Downloaded: '{downloaded_content}'")
        else:
            print(f"   ✗ Content mismatch!")
            print(f"     Original:   '{test_content}'")
            print(f"     Downloaded: '{downloaded_content}'")
            return False
    else:
        print("   ✗ Downloaded file not found")
        return False
    
    # Cleanup
    print("\n7. Cleaning up...")
    run_command(f"python src/client/cli.py delete {test_file}")
    for f in [test_file, download_file]:
        if os.path.exists(f):
            os.remove(f)
    print("   ✓ Cleaned up test files")
    
    print("\n" + "="*80)
    print("  ✓ ALL TESTS PASSED!")
    print("="*80)
    return True

if __name__ == '__main__':
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Test error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
