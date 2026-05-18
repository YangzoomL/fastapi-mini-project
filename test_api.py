import requests

BASE_URL = "http://localhost:8000"
try: 
#data to create a new user
    response= requests.post(
        f"{BASE_URL}/users", 
        json={
            "name": "Alice",
            "email": "alice@example.com",
            "age": 28
        }, 
        timeout=5
    )

    print(f" Status: {response.status_code}")
    print(f"  Body:   {response.json()}")   

    # Get all users
    response = requests.get(f"{BASE_URL}/users", timeout=5)
    print(f" Status: {response.status_code}")
    print(f"  Body:   {response.json()}")

    # Get a user by ID
    response = requests.get(f"{BASE_URL}/users/1", timeout=5)
    print(f" Status: {response.status_code}")
    print(f"  Body:   {response.json()}")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to the API.")

except requests.exceptions.Timeout:
    print("Error: took too long to get a response from the API.")