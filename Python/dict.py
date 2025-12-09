fname = input("Enter file:")    # mbox-short.txt
fh = open(fname)            # open file
dic = dict()            # create empty dictionary
for line in fh:     # read each line in file
    if line.startswith("From "):    # if line starts with "From "
        words = line.split()    # split line into words
        email = words[1]    # email is the second word
        dic[email] = dic.get(email,0)+1   # add email to dictionary and count
max_email = None    # create empty variable
max_count = None    # create empty variable
for email, count in dic.items():   # for each key in dictionary
    if max_count is None or count > max_count:   # if count is greater than max_count
        max_email = email    # email is max_email
        max_count = count    # count is max_count  
print(max_email, max_count)    # print max_email and max_count