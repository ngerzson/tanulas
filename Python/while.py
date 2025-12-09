n = 5
while n > 0:    # while n is greater than 0, do the following    
    print(n) 
    n = n - 1
print('All done')

while True:    # infinite loop
    X = input('> ')
    if X == 'done':
        break
    print(X)
print('Done!')