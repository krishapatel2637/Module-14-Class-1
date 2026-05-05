#0,1,1,2,3,5,8,13,21,.....
first = 0
second = 1
n = int(input("Enter how many numbers you want of fibonacci series:"))
if(n<=2):
    print("Please enter a valid number greater than 2!!")
else:
    print("The fibonacci series is")
    print(first)
    print(second)
    for i in range(2,n):
        third = first + second
        print(third)
        first = second
        second = third