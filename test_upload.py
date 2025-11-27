import requests
import os
import sys

def test_upload():
    """Test file upload to DFSS system"""
    print("Testing DFSS File Upload...")
    print("=" * 50)
    
    # Create a small test file
    test_filename = "test_upload.txt"
    test_content = "This is a test file for DFSS upload functionality. Hello DFSS!"
    
    with open(test_filename, 'w') as f:
        f.write(test_content)
    
    file_size = len(test_content)
    print(f"✓ Created test file: {test_filename} ({file_size} bytes)")
    
    try:
        print(f"✓ Attempting upload to: http://localhost:5000/upload")
        
        # Test upload
        with open(test_filename, 'rb') as f:
            files = {'file': (test_filename, f, 'text/plain')}
            response = requests.post(
                "http://localhost:5000/upload",
                files=files,
                timeout=30
            )
        
        print(f"✓ Response Status: {response.status_code}")
        print(f"✓ Response Headers: {dict(response.headers)}")
        print(f"✓ Response Content: {response.text}")
        
        if response.status_code == 200:
            print("🎉 UPLOAD SUCCESSFUL!")
            result = response.json()
            print(f"   File: {result.get('filename', 'Unknown')}")
            print(f"   Size: {result.get('size', 'Unknown')} bytes")
            print(f"   Chunks: {result.get('chunks', 'Unknown')}")
        else:
            print("❌ UPLOAD FAILED")
            if response.status_code == 500:
                print("   Internal Server Error - Check backend logs")
            elif response.status_code == 413:
                print("   File too large")
            elif response.status_code == 415:
                print("   Unsupported file type")
                
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error - Is the metadata server running on localhost:5000?")
    except requests.exceptions.Timeout:
        print("❌ Request Timeout - Server took too long to respond")
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
    
    finally:
        # Clean up test file
        if os.path.exists(test_filename):
            os.remove(test_filename)
            print(f"✓ Cleaned up test file: {test_filename}")
    
    print("=" * 50)

if __name__ == '__main__':
    test_upload()