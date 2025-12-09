import urllib.request
import json

# Prompt for URL input
url = input("Enter URL: ")  # http://py4e-data.dr-chuck.net/comments_42.json
print(f"Retrieving {url}")

# Read JSON data from the URL
response = urllib.request.urlopen(url)
data = response.read()
print(f"Retrieved {len(data)} characters")

# Parse the JSON data
parsed_data = json.loads(data)

# Extract the 'comments' array and sum the 'count' values
comments = parsed_data["comments"]
total_sum = sum(comment["count"] for comment in comments)

# Print the result
print(f"Sum: {total_sum}")