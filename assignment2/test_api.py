import requests
import json

url = "http://127.0.0.1:8000/api/students/"

headers = {
    "Content-Type": "application/json"
}

data = {
    "name": "Rishabh kumar tiwari",
    "age": 21,
    "course": "Python"
}

try:
    response = requests.post(url, headers=headers, data=json.dumps(data))
    
    if response.status_code == 201:
        print("Success! Student added.")
        print("Response:", response.json())
        
        # Verify by fetching all students
        print("\nFetching all students from database:")
        get_response = requests.get(url)
        students = get_response.json()
        for student in students:
            print(f"ID: {student['id']} | Name: {student['name']} | Course: {student['course']}")
            
    else:
        print(f"Failed to add student. Status code: {response.status_code}")
        print("Response:", response.text)

except Exception as e:
    print(f"Error occurred: {e}")
    print("Ensure the server is running on port 8000.")
