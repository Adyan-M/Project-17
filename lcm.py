def find_hcf(x,y):
    if x>y:
        smaller  = y
    else:
        smaller = x
    for i in range(1,smaller + 1):
        if x % i == 0 and y % i == 0:
            hcf = i  
    return hcf
num = int(input("Enter number 1:"))
num2 = int(input("Enter number 2:"))

LCM  =  num*num2 /find_hcf(num,num2)
print(f"The result of {num} and {num2} is {LCM}")