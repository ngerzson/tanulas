h = float(input("Enter Hours:"))
r = float(input("Enter Rate:"))

def computepay(h, r):
    if h > 40:
        pay = (40*r)+((h-40)*(r*1.5))
    else:
        pay = h*r       
    return pay

p = computepay(h,r)
print("Pay", p)     # print the pay or print("Pay", computepay(h,r))