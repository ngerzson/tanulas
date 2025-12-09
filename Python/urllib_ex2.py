import urllib.request
from bs4 import BeautifulSoup

# URL for the actual data (replace this with your own URL)
url = 'https://py4e-data.dr-chuck.net/comments_2149095.html'

# Open the URL and read the HTML content
response = urllib.request.urlopen(url)
html = response.read()

# Parse the HTML with BeautifulSoup
soup = BeautifulSoup(html, 'html.parser')

# Find all <span> tags with the class 'comments'
span_tags = soup.find_all('span', class_='comments')

# Initialize a variable to hold the sum
total_sum = 0

# Loop through each <span> tag, extract the number, and add it to the sum
for tag in span_tags:
    total_sum += int(tag.text)

# Print the final sum
print("Sum of numbers:", total_sum)
