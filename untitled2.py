def GCD(a , b):
    if a < b:
        small = a
    else :
        small = b
        
    for i in  range(1, small + 1):
            print("a % i =",a % i,", b % i =", b % i)
            if((a % i == 0) and (b % i == 0)):
                gcd = i
    return gcd
a = 12
b = 18

print (GCD(a,b))    

