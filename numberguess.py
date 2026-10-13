import random # random module

print("welcome to number guessing game")
print("your game will start in 3 seconds")
count = 1
while count <= 3:
    print(count)
    count += 1
cnum = random.randrange(1, 101) # computer's number between 1 to 101
userinput = int(input("enter your number :"))

if cnum > userinput:
    print("computer number :", cnum)
    print("your number is too low")
elif cnum < userinput:
    print("computer number :", cnum)
    print("your number is too high")
else:
    print("computer number :", cnum)
    print("your number is equal")


