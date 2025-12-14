import psutil
import requests
import time
import json

# Configuration
NODE_RED_URL = "http://127.0.0.1:1880/update-sensor"

def get_system_metrics():
    """Gathers system metrics using psutil."""
    cpu_usage = psutil.cpu_percent(interval=1)
    memory_info = psutil.virtual_memory()
    ram_usage = memory_info.percent
    
    return {
        "cpu": cpu_usage,
        "ram": ram_usage,
        "timestamp": time.time()
    }

def send_data(data):
    """Sends metrics to Node-RED via HTTP POST."""
    try:
        headers = {'Content-type': 'application/json'}
        response = requests.post(NODE_RED_URL, data=json.dumps(data), headers=headers)
        if response.status_code == 200:
            print(f"✅ Data sent: CPU {data['cpu']}% | RAM {data['ram']}%")
        else:
            print(f"⚠️ Failed to send: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to Node-RED. Is it running?")

if __name__ == "__main__":
    print("🚀 System Monitor Started... Press Ctrl+C to stop.")
    try:
        while True:
            metrics = get_system_metrics()
            send_data(metrics)
            time.sleep(2) # Wait 2 seconds before next update
    except KeyboardInterrupt:
        print("\n🛑 Monitor stopped.")