import requests

url = 'http://127.0.0.1:5000/predict'

# Open the image file in binary mode
# MAKE SURE 'car.jpg' exists in your folder, or change the name below!
file_path = 'dog.jpg' 

try:
    with open(file_path, 'rb') as f:
        # The key 'file' must match request.files['file'] in Flask
        files = {'file': f}
        response = requests.post(url, files=files)

    print("Status Code:", response.status_code)
    print("Response:", response.json())

except FileNotFoundError:
    print(f"Error: Could not find file '{file_path}'. Please add an image to the folder.")