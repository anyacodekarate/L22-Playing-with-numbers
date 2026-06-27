numbersmallest=int(input("Enter your smallest number "))
numberlargest=int(input("Enter your largest number "))

while(numbersmallest):
    numberstore=numbersmallest
    numbersmallest=numberlargest%numbersmallest
    numberlargest=numberstore

print("HCF of the numbers is",numberlargest)