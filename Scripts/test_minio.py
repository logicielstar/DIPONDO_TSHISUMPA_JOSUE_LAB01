import os
import socket
import urllib.request
import urllib.error
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("MINIO_ENDPOINT", "http://127.0.0.1:9000").rstrip("/")
console_url = os.getenv("MINIO_CONSOLE_URL", "http://127.0.0.1:9001").rstrip("/")
buckets = [
    os.getenv("MINIO_BUCKET_BRONZE", "upl-bronze"),
    os.getenv("MINIO_BUCKET_SILVER", "upl-silver"),
    os.getenv("MINIO_BUCKET_GOLD", "upl-gold"),
]

def check_tcp(host: str, port: int, timeout: float = 3.0) -> bool:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False

def check_http_health(url: str, timeout: float = 4.0) -> str:
    health_url = f"{url}/minio/health/live"
    try:
        with urllib.request.urlopen(health_url, timeout=timeout) as resp:
            return f"HTTP {resp.status}"
    except urllib.error.HTTPError as e:
        return f"HTTP {e.code} ({e.reason})"
    except urllib.error.URLError as e:
        return f"URL error: {e.reason}"
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    print("=== Verification MinIO (LAB-01) ===")
    print(f"API Endpoint   : {endpoint}")
    print(f"Console URL    : {console_url}")
    print(f"Buckets cibles : {', '.join(buckets)}")
    print(f"TCP 127.0.0.1:9000 (API)     : {'OPEN' if check_tcp('127.0.0.1', 9000) else 'CLOSED/UNREACHABLE'}")
    print(f"TCP 127.0.0.1:9001 (Console) : {'OPEN' if check_tcp('127.0.0.1', 9001) else 'CLOSED/UNREACHABLE'}")
    print(f"Health check live              : {check_http_health(endpoint)}")
