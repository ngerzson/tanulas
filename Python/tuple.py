file_name = 'mbox-short.txt'
try:
    file_handle = open(file_name)
except:
    print("File cannot be opened:", file_name)
    exit()

hour_counts = {}

for line in file_handle:
    line = line.strip()
    if line.startswith("From "):
        words = line.split()
        time = words[5]
        hour = time.split(':')[0]
        hour_counts[hour] = hour_counts.get(hour, 0) + 1

file_handle.close()

sorted_hours = sorted(hour_counts.items())

for hour, count in sorted_hours:
    print(hour, count)