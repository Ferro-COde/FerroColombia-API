import urllib.request
import json
import time
import subprocess
import sys
import os

def run_server():
    # Start the server as a subprocess using the venv python
    python_exe = os.path.abspath(r".venv\Scripts\python.exe")
    if not os.path.exists(python_exe):
        print(f"Warning: venv python not found at {python_exe}, using system python.")
        python_exe = sys.executable
    
    print(f"Starting server with: {python_exe}")
    process = subprocess.Popen([python_exe, "-m", "uvicorn", "app.main:app", "--port", "8000"], 
                               cwd=os.getcwd(),
                               stdout=subprocess.PIPE, 
                               stderr=subprocess.PIPE)
    time.sleep(5) # Wait for server to start
    return process

def test_payload():
    url = "http://127.0.0.1:8000/reportes/"
    with open("test_payload.json", "r") as f:
        payload = json.load(f)
    
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
    
    print("Sending payload...")
    try:
        with urllib.request.urlopen(req) as response:
            status_code = response.getcode()
            response_body = response.read().decode('utf-8')
            print(f"Status Code: {status_code}")
            print(f"Response: {response_body}")
            if status_code == 201:
                print("SUCCESS: Report created.")
    except urllib.request.HTTPError as e:
        print(f"HTTP Error: {e.code}")
        print(e.read().decode('utf-8'))
    except Exception as e:
        print(f"Error sending request: {e}")

if __name__ == "__main__":
    if os.path.exists("sql_app.db"):
        try:
            os.remove("sql_app.db")
            print("Removed old sql_app.db")
        except:
            pass

    server_process = run_server()
    try:
        test_payload()
    finally:
        server_process.terminate()
        stdout, stderr = server_process.communicate()
        print("Server Output:\n", stdout.decode(errors='ignore'))
        print("Server Errors:\n", stderr.decode(errors='ignore'))
