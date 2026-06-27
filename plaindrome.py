number=int(input("enter your number "))

original_number=number
reversed_number=0

while number>0:
    digits=number%10
    reversed_number=reversed_number*10+digits
    number//=10

if original_number==reversed_number:
    print(original_number,"is a plaindrome number")
else:
    print("Its not a palindrome number")