message = input("Enter the message:")
letter = input("Enter the letter:")
count = 0
for i in message:
    if(i == letter):
        count = count + 1
print(count)