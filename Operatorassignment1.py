# 1. What is the difference between = and ==?
# = is an assignment operator and == means equal to


# 2. What is the output of 10 % 3?

a= 10
b= 3
c = a % b

print(c)
print(not c)
# 3. Write an example using the not operator.
not(10<3)


# 4. What will this print be?
a = 4
b = 2
print(a ** b // b)


# B. Coding Practice
# 1. Area and Perimeter of a Rectangle
length = 8
width = 3
area = length * width
perimeter = 2 * (length + width)
print("Area:", area) 
print("Perimeter:", perimeter)


# 2. Check if a Number is Even
num = int(input("Enter the number: "))
print(num % 2 == 0)