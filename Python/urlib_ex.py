import urllib.request, urllib.parse, urllib.error
fhand = urllib.request.urlopen('https://dax.do/')  
for line in fhand:
    print(line.decode().strip())
