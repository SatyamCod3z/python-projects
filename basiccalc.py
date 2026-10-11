print("there are 4 basic operations in this calculator")
print("1 - Addition")
print("2 - subtraction")
print("3 - multiplication")
print("4 - division")

option = int(input("choose an operation :"))

if(option in [1, 2, 3, 4]):
    n1 = float(input("enter 1st number :"))
    n2 = float(input("enter 2nd number :"))

    if(option == 1):
        result = n1 + n2
    elif(option == 2):
        result = n1 - n2
    elif(option == 3):
        result = n1 * n2
    elif(option == 4):
        result = n1 / n2

else:
    print("invalid operation is selected...")
   

print("result is loading...")
print("the result of the operation is : {}".format(result))

