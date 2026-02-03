import requests
import json

# Test the backend API
def test_backend():
    url = "http://localhost:5000/ask"
    
    # Test question
    test_data = {
        "question": "Who is virat kohali"
    }
    
    try:
        response = requests.post(url, json=test_data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        # Print raw content to see encoding
        print(f"Raw content: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_backend()