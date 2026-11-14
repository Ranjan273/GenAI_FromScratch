## Armstrong Number

num = int(input("Enter the number : "))

temp = num
digits = len(str(num))
total=0

while temp>0:
    digit = temp%10
    total=total+ digit**digits
    temp//=10

if total==num:
    print(num,"is a Armstrong number")
else:
    print(num," is not a armstrong number")
