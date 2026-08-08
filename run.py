import os
import sys
import uvicorn
import socket

def find_available_port(start_port=8000, max_attempts=50):
    for port in range(start_port, start_port + max_attempts):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(('127.0.0.1', port)) != 0:
                return port
    return start_port

if __name__ == "__main__":
    port = find_available_port(8000)
    print("=" * 75)
    print("[+] AEGISOPS AI -- AUTONOMOUS MULTI-AGENT SOC INTELLIGENCE PLATFORM")
    print("=" * 75)
    print(f"[*] Starting Autonomous Security Operations Swarm on http://127.0.0.1:{port}")
    print(f"[*] Active Agents: 9 Intelligent Cyber Defense Agents")
    print(f"[*] API Documentation: http://127.0.0.1:{port}/docs")
    print("=" * 75)
    
    uvicorn.run("backend.main:app", host="127.0.0.1", port=port, reload=False)
