import urllib.request
import urllib.parse
import json

# Base API URL
service_url = "http://py4e-data.dr-chuck.net/opengeo?"

# Prompt for location
location = input("Enter location: ")
if not location:
    print("No location provided. Exiting...")
    exit()

# Encode the location into a query string
params = {"q": location}
query_string = urllib.parse.urlencode(params)
url = service_url + query_string

# Retrieve the data
print(f"Retrieving {url}")
response = urllib.request.urlopen(url)
data = response.read().decode()
print(f"Retrieved {len(data)} characters")

# Parse the JSON data
try:
    json_data = json.loads(data)
except json.JSONDecodeError:
    print("Error parsing JSON data.")
    exit()

# Extract the first plus_code
plus_code = json_data.get("plus_code")
if plus_code:
    print(f"Plus code: {plus_code}")
else:
    print("No plus code found in the response.")
