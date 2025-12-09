item = ["M", "I", "S", "S", "O", "U", "R", "I"]
for val in item:
   val = val + "!"
   print(val)

weather = ["sunny", "cloudy", "partially sunny", "rainy", "storming", "windy", "foggy", "snowy", "hailing"]

for cond in weather:
    print(cond)

largest_so_far = -1
print("Before", largest_so_far)
for the_num in [9, 41, 12, 3, 74, 15]:
    if the_num > largest_so_far:    # if the number is greater than the largest number in the list
        largest_so_far = the_num # the largest number in the list
    print(largest_so_far, the_num)  # print the largest number in the list
print("After", largest_so_far)   # print the largest number in the list

found = False  
print("Before", found)  
for value in [9, 41, 12, 3, 74, 15]:  
    if value == 3:  
        found = True  
print("After", found)

smalest_so_far = None   # None is a special constant value which we can store in a variable to mark the variable as "empty"
print("Before", smalest_so_far)     
for the_num in [9, 41, 12, 3, 74, 15]:       # for each number in the list  
    if smalest_so_far is None:  
        smalest_so_far = the_num  
    elif the_num < smalest_so_far:  
        smalest_so_far = the_num  
    print(smalest_so_far, the_num)
print("After", smalest_so_far)

n = int(input("How many odd number do you want to add together: "))  # ask the user how many odd numbers they want to add together
theodd = 1  # the first odd number is 1
sum = 0     # the sum of the odd numbers is 0
for i in range(n):   # for each number in the range of n
    sum = sum + theodd  # add the odd number to the sum
    theodd = theodd + 2       # the next odd number is the current odd number plus 2   
print("The sum of",n,"odd number is", sum)
