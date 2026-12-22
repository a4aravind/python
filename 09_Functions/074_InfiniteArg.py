def print_mul_arg(*my_list):
    # args - List
    for i in my_list:
        print(i)


print_mul_arg("Aravind")
print_mul_arg(2, 3, 1, 4, 3, 2, 2, 2, 2, 2, 2)
print_mul_arg("Aravind", "S")
print_mul_arg("Aravind", "S", "third")
print_mul_arg("Aravind", "S", "third", 3.14)
print_mul_arg("Aravind", "S", "third", 3.14, True)


def make_pizza(*toppings):
    print(toppings)


Aravind = make_pizza("cheese","corn")
Bhuvanesh = make_pizza("cheese","corn","paneer","capsicm")
Jagan = make_pizza("tomato")