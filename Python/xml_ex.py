import urllib.request
import xml.etree.ElementTree as ET

# Prompt for URL
url = "https://py4e-data.dr-chuck.net/comments_2149097.xml"         
print('Retrieving', url)        

# Read XML data from URL
data = urllib.request.urlopen(url).read()
print('Retrieved', len(data), 'characters')

# Parse XML data
tree = ET.fromstring(data)

# Find all <count> tags
counts = tree.findall('.//count')

# Extract and sum the numbers in <count> tags
sum_counts = sum(int(count.text) for count in counts)
print('Sum:', sum_counts)