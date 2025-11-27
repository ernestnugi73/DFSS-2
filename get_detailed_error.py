import requests
import traceback

def get_detailed_error():
    try:
        response = requests.get("http://localhost:5003/retrieve/chunk_test_file.txt_0", timeout=10)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Exception: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    get_detailed_error()