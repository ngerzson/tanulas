fname = input("Enter file name: ")
fh = open(fname)
count = 0
for i in fh:
    if i.startswith("From "):
        words = i.split()
        print(words[1])
        count = count + 1
print("There were", count, "lines in the file with From as the first word")    
