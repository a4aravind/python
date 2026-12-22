user_input = int(input("Enter a number"))

# Normal way
# if user_input % 2 == 0:
#     print("even")
# else:
#     print("odd")


# # Alternate way of doing this via the lamda
print((lambda num: "Even" if num % 2 == 0 else "Odd")(user_input))