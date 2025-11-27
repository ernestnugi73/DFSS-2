import requests
import sys

def check_backend_health():
    """Check the health of all backend services"""
    print("Checking DFSS Backend Health...")
    print("=" * 50)
    
    services = {
        "Metadata Server": "http://localhost:5000/health",
        "Storage Node 1": "http://localhost:5001/health", 
        "Storage Node 2": "http://localhost:5002/health",
        "Storage Node 3": "http://localhost:5003/health"
    }
    
    all_healthy = True
    
    for service_name, url in services.items():
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                health_data = response.json()
                status = health_data.get('status', 'unknown')
                chunks = health_data.get('chunks_stored', 0)
                print(f"✅ {service_name}: {status} ({chunks} chunks)")
            else:
                print(f"❌ {service_name}: HTTP {response.status_code}")
                all_healthy = False
        except requests.exceptions.ConnectionError:
            print(f"❌ {service_name}: Cannot connect")
            all_healthy = False
        except Exception as e:
            print(f"❌ {service_name}: Error - {e}")
            all_healthy = False
    
    print("=" * 50)
    
    if all_healthy:
        print("🎉 All backend services are healthy!")
        return True
    else:
        print("💥 Some services are not responding. Please check:")
        print("   - Are all services running?")
        print("   - Are the ports correct?")
        print("   - Check service logs for errors")
        return False

if __name__ == '__main__':
    check_backend_health()