import requests
import json

BASE_URL = "http://localhost:5555"

def test_create_invalid_appearance():
    data = {
        "rating": 10,
        "episode_id": 1,
        "guest_id": 2
    }
    response = requests.post(f"{BASE_URL}/appearances", json=data)
    print("\nPOST /appearances (Invalid):")
    print(response.status_code)
    print(json.dumps(response.json(), indent=2))

if __name__ == "__main__":
    try:
        test_create_invalid_appearance()
    except requests.exceptions.ConnectionError:
        print("Failed to connect. Make sure the Flask server is running.")
