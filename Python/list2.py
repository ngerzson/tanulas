fhand = input("Enter file name: ")  # Use the file name mbox-short.txt as the file name
fh = open(fhand)            # open the file
lst = list()                # create an empty list
for i in fh:
    words = i.split()       # split the line into words
    for w in words:        # iterate through the words
        if w not in lst:    # check if the word is not in the list
            lst.append(w)      # add the word to the list if it is not already in the list
lst.sort()
print(lst)  # print the list of words in the file
