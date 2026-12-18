from fonctions import addition, soustraction, multiplication, division

a = float(input("Premier nombre : "))
b = float(input("Second nombre : "))
op = input("Opération (+, -, *, /) : ")

if op == "+":
    print(addition(a, b))
elif op == "-":
    print(soustraction(a, b))
elif op == "*":
    print(multiplication(a, b))
elif op == "/":
    print(division(a, b))
else:
    print("Opération inconnue")