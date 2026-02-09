import requests

# The URL of your running Flask server
url = 'http://127.0.0.1:5000/predict'

# The data we want to send
payload = {'filename': 'test_image.jpg'}

# Send the POST request
response = requests.post(url, json=payload)

# Print the answer from the server
print("Status Code:", response.status_code)
print("Response JSON:", response.json())