mark1 = int(input("Enter Maths mark: "))
mark2 = int(input("Enter Science mark: "))
mark3 = int(input("Enter English mark: "))

total = mark1 + mark2 + mark3
average = total / 3

print("Total =", total)
print("Average =", average)

if average >= 90:
    print("Grade A")

elif average >= 75:
    print("Grade B")

elif average >= 50:
    print("Grade C")

else:
    print("Fail")