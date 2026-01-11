import requests
import json

BASE_URL = "http://localhost:5555"

def test_get_episodes():
    response = requests.get(f"{BASE_URL}/episodes")
    print("\nGET /episodes:")
    print(response.status_code)
    print(json.dumps(response.json(), indent=2))

def test_get_episode_by_id(id):
    response = requests.get(f"{BASE_URL}/episodes/{id}")
    print(f"\nGET /episodes/{id}:")
    print(response.status_code)
    print(json.dumps(response.json(), indent=2))

def test_get_guests():
    response = requests.get(f"{BASE_URL}/guests")
    print("\nGET /guests:")
    print(response.status_code)
    print(json.dumps(response.json(), indent=2))

def test_create_appearance():
    data = {
        "rating": 5,
        "episode_id": 1,
        "guest_id": 2
    }
    response = requests.post(f"{BASE_URL}/appearances", json=data)
    print("\nPOST /appearances:")
    print(response.status_code)
    print(json.dumps(response.json(), indent=2))

if __name__ == "__main__":
    try:
        test_get_episodes()
        test_get_episode_by_id(1)
        test_get_guests()
        test_create_appearance()
    except requests.exceptions.ConnectionError:
        print("Failed to connect. Make sure the Flask server is running.")
