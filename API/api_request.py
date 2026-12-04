
import urllib.request
import json

# API URL
url = "https://jsonplaceholder.typicode.com/posts/1"

# Send API request
response = urllib.request.urlopen(url)

# Read API response
data = json.loads(response.read().decode("utf-8"))

# Display response
print("API Response:")
print(json.dumps(data, indent=4))

# Save response as JSON file
with open("api_response.json", "w") as file:
    json.dump(data, file, indent=4)

print("\nAPI response saved successfully!")
