a = int(input("Enter number A: ")) #taking input from user
b = int(input("Enter number B: ")) #taking input from user

def addtwo(a, b): #defining a function  addtwo with two arguments a and b
    added = a+b #adding the two arguments
    return added #returning the added value

x = addtwo(a, b) #calling the function addtwo with arguments a and b
print('The result of A+B:',x)    #printing the added value


