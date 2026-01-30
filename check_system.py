import sys
import subprocess
import shutil
from pathlib import Path

# Try importing critical libraries for checks
try:
    import requests
except ImportError:
    requests = None

try:
    import torch
except ImportError:
    torch = None

from loguru import logger

# Configure simple logger
logger.remove()
logger.add(sys.stderr, format="<level>{message}</level>")

def check_python_version():
    """Check if Python version is >= 3.10"""
    major, minor = sys.version_info[:2]
    required = (3, 10)
    current = f"{major}.{minor}"
    
    if (major, minor) >= required:
        print(f"✅ PASS: Python Version ({current})")
    else:
        print(f"❌ FAIL: Python Version ({current} < 3.10)")

def check_apple_metal_mps():
    """Check for Apple Metal (MPS) availability in PyTorch"""
    if torch is None:
        print("❌ FAIL: Apple Metal (MPS) - PyTorch not installed")
        return

    try:
        if torch.backends.mps.is_available():
            print("✅ PASS: Apple Metal (MPS) Available")
        else:
            print("❌ FAIL: Apple Metal (MPS) Not Available")
    except Exception as e:
        print(f"❌ FAIL: Apple Metal (MPS) Error: {e}")

def check_ffmpeg_videotoolbox():
    """Check if FFmpeg supports videotoolbox hardware acceleration"""
    ffmpeg_path = shutil.which("ffmpeg")
    if not ffmpeg_path:
        print("❌ FAIL: FFmpeg - Not found in PATH")
        return

    try:
        result = subprocess.run(
            ["ffmpeg", "-codecs"], 
            capture_output=True, 
            text=True, 
            check=False
        )
        if "videotoolbox" in result.stdout:
            print("✅ PASS: FFmpeg Hardware Acceleration (videotoolbox)")
        else:
            print("❌ FAIL: FFmpeg Hardware Acceleration (videotoolbox not found in codecs)")
    except Exception as e:
        print(f"❌ FAIL: FFmpeg Check Error: {e}")

def check_ollama():
    """Check connectivity to Ollama"""
    url = "http://localhost:11434/api/tags"  # Use /tags for a lightweight GET check
    
    if requests is None:
        print("❌ FAIL: Ollama Check - 'requests' library not installed")
        return

    try:
        response = requests.get(url, timeout=2)
        if response.status_code == 200:
            print("✅ PASS: Ollama Connectivity")
        else:
            print(f"❌ FAIL: Ollama Connectivity (Status: {response.status_code})")
    except requests.exceptions.ConnectionError:
        print("❌ FAIL: Ollama Connectivity (Connection refused - Is Ollama running?)")
    except Exception as e:
        print(f"❌ FAIL: Ollama Connectivity Error: {e}")

def main():
    print("Running System Health Checks for Project Talos on M4...\n")
    
    check_python_version()
    check_apple_metal_mps()
    check_ffmpeg_videotoolbox()
    check_ollama()
    
    print("\nHealth Check Complete.")

if __name__ == "__main__":
    main()
