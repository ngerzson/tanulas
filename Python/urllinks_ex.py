import urllib.request
from bs4 import BeautifulSoup

# URL for the actual problem (replace this with your own URL)
url = 'http://py4e-data.dr-chuck.net/known_by_Sung.html'

# Number of times to follow links and position of the link to follow
follow_count = 7
position = 18

# Function to extract the name from the current page
def get_next_url(current_url, position):
    # Open the URL and read the HTML content
    response = urllib.request.urlopen(current_url)
    html = response.read()

    # Parse the HTML with BeautifulSoup
    soup = BeautifulSoup(html, 'html.parser')

    # Find all the anchor tags (<a>) and get the href attributes
    tags = soup.find_all('a')
    links = [tag.get('href') for tag in tags]

    # Select the link at the given position (position starts from 1)
    next_url = links[position - 1]
    name = next_url.split('_')[-1].split('.')[0]
    
    return next_url, name

# Start from the initial URL
current_url = url
for i in range(follow_count):
    # Get the next URL and the name at that position
    current_url, name = get_next_url(current_url, position)
    print(f"Step {i + 1}: {name}")

# Final result is the last name we get after following the links
print("Last name:", name)
