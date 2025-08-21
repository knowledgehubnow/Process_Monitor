import psutil
import socket
import requests
import json
import time
import configparser
from datetime import datetime

def get_config():
    config = configparser.ConfigParser()
    config.read('agent_config.ini')
    return {
        'api_endpoint': config.get('DEFAULT', 'ApiEndpoint', fallback='http://localhost:8000/api/processes/'),
        'api_key': config.get('DEFAULT', 'ApiKey', fallback='x7k9p3m2n5q8r4t6')
    }

def get_process_info():
    processes = []
    hostname = socket.gethostname()
    
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_info', 'ppid']):
        try:
            process_info = {
                'pid': proc.info['pid'],
                'name': proc.info['name'],
                'cpu_percent': proc.info['cpu_percent'],
                'memory_mb': proc.info['memory_info'].rss / 1024 / 1024,  # Convert to MB
                'parent_pid': proc.info['ppid'],
                'hostname': hostname,
                'timestamp': datetime.now().isoformat()
            }
            processes.append(process_info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    
    return processes

def send_process_data(config):
    try:
        process_data = get_process_info()
        headers = {'Authorization': f'Bearer {config["api_key"]}'}
        response = requests.post(
            config['api_endpoint'],
            json=process_data,
            headers=headers,
            timeout=10
        )
        response.raise_for_status()
        print(f"Data sent successfully: {response.status_code}")
    except requests.RequestException as e:
        print(f"Error sending data: {e}")

def main():
    config = get_config()
    while True:
        send_process_data(config)
        time.sleep(60)  # Send data every minute

if __name__ == "__main__":
    main()