import requests
import json

# Test the /review endpoint
url = "http://localhost:5000/review"

test_code = """def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)

result = calculate_average([])
print(result)"""

payload = {"code": test_code}

try:
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        result = response.json()
        print("✅ SUCCESS! Review received:")
        print("=" * 60)
        print(result['markdown'])
        print("=" * 60)
    else:
        print(f"❌ ERROR: Status {response.status_code}")
        print(response.json())
except Exception as e:
    print(f"❌ Connection error: {e}")
