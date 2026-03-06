factorial =1
num =5
for i in range(1,num+1):
    factorial = factorial * i   
print(factorial)

def factorial(num):
    facto =1
    while num > 0:
        if num==1:
            return facto
        else:
            facto = facto * facto(num-1)
            num = num -1  
        return factorialadd

# version 2
def factorial(num):
    if num == 1:
        return 1
    else:
        return num * factorial(num-1)   
    
    