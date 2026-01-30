import sys
import os

# Add project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.llm_service import LLMClient
import json

def test_llm_generation():
    print("Testing LLM Client...")
    
    # Instantiate client
    try:
        client = LLMClient()
        print(f"Client initialized with model: {client.model}")
    except Exception as e:
        print(f"❌ FAIL: Client Init Error: {e}")
        return

    # Test Generation
    topic = "Why cats purr"
    try:
        print(f"Generating script for: '{topic}'...")
        result = client.generate_script(topic)
        
        # Validation
        if not isinstance(result, dict):
             print("❌ FAIL: Result is not a dictionary")
             return

        if "script" in result:
             print("✅ PASS: 'script' key found in response")
             print(json.dumps(result, indent=2))
        else:
             print("❌ FAIL: 'script' key missing from response")
             print(f"Response: {result}")

    except Exception as e:
        print(f"❌ FAIL: Generation Error: {e}")

if __name__ == "__main__":
    test_llm_generation()
