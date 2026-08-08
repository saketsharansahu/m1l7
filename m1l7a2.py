print("we will calculate your grade")
print("enter your marks for each subject")
math = int(input("enter your maths mark"))
science = int(input("enter your science mark"))
sst = int(input("enter your sst mark"))
computer_science = int(input("enter your compurter science marks"))
total = math + science + sst + computer_science
avg = total / 4
valid_range = range(0, 101)
if avg not in valid_range:
    print("invalid range")
elif avg in range (91, 101):
    print("your grade is a1")
elif avg in range(81, 91):
    print("your grade is a2")
elif avg in range(71, 81):
    print("your grade is b1")
elif avg in range(61, 71):
    print("your grade is b2")
elif avg in range(41, 61):
    print("your grade is c1")
elif avg in range(33, 41):
    print("your grade is c2")
elif avg in range(0, 33):
    print("your mark is d1")