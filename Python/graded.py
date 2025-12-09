largest = None
smallest = None
while True:
    num = input("Enter a number: ")
    if num == "done":
        break
    try:
        num = int(num)
        if largest is None or num > largest:    # if the number is greater than the largest number in the list      
            largest = num
        if smallest is None or num < smallest:  # if the number is less than the smallest number in the list 
            smallest = num
    except:
        print('Invalid input')
    

print("Maximum is", largest)
print("Minimum is", smallest)