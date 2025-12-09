import sqlite3

# Connect to SQLite database (creates file if it doesn't exist)
conn = sqlite3.connect('emaildb.sqlite')
cur = conn.cursor()

# Reset table
cur.execute('DROP TABLE IF EXISTS Counts')

# Create table with 'org' instead of 'email'
cur.execute('''
CREATE TABLE Counts (org TEXT, count INTEGER)''')

# Open the file
fname = input('Enter file name: ')
if len(fname) < 1: fname = 'mbox.txt'
fh = open(fname)

# Process each line
for line in fh:
    if not line.startswith('From: '): 
        continue
    pieces = line.split()
    email = pieces[1]  # Get full email
    domain = email.split('@')[1]  # Extract domain

    # Check if the domain exists in the table
    cur.execute('SELECT count FROM Counts WHERE org = ? ', (domain,))
    row = cur.fetchone()
    
    if row is None:
        cur.execute('INSERT INTO Counts (org, count) VALUES (?, 1)', (domain,))
    else:
        cur.execute('UPDATE Counts SET count = count + 1 WHERE org = ?', (domain,))

# Commit after processing all lines (improves performance)
conn.commit()

# Display top 10 results
sqlstr = 'SELECT org, count FROM Counts ORDER BY count DESC LIMIT 10'
for row in cur.execute(sqlstr):
    print(str(row[0]), row[1])

# Close connection
cur.close()
