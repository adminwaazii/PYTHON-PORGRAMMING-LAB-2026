numbers=input("enter numbers:").split(",")
for i in range(len(numbers)):
    if int(numbers[i])>100:
        numbers[i]="over"
print(numbers)
