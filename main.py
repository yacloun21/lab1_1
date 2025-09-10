def evkl(a,b):
    a,b = b, a % b 
    return a 

print(evkl(40,10))