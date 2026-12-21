input1= int(input("Enter a number1: "))
input2= int(input("Enter a number2: "))

Quotient1 = input1 // input2
Remainder1 = input1 % input2

Quotient_Decimal = input1 / input2

Result = divmod(input1, input2)

print("Quotient of the 2 inputs is : ", Quotient1)
print("Remainder of the 2 inputs is : ", Remainder1)
print("Quotient (Decimal) of the 2 inputs is : ", Quotient_Decimal)
print("Quotient and Remainder of the 2 inputs is : ", Result)
