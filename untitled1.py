def euclidea(x,y):
    while y!= 0:
        x,y = y,x%y
    return x
def main():
    x = 12    
    y = 18
    greatest = euclidea(x, y)
    lowest = (x*y)/greatest
    print("Lowest:",lowest)
main()    
        