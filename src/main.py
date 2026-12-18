# Calculatrice en ligne de commande
# Utilise les fonctions définies dans fonctions.py
from fonctions import addition, soustraction, multiplication, division

print("=== Calculatrice ===")
print("Tapez 'q' pour quitter")

while True:
    # Lecture du premier nombre (ou 'q' pour quitter)
    saisie = input("Premier nombre : ")
    if saisie == "q":
        print("Au revoir !")
        break

    a = float(saisie)
    b = float(input("Second nombre : "))
    op = input("Opération (+, -, *, /) : ")

    # Choix de l'opération
    if op == "+":
        print("Résultat :", addition(a, b))
    elif op == "-":
        print("Résultat :", soustraction(a, b))
    elif op == "*":
        print("Résultat :", multiplication(a, b))
    elif op == "/":
        print("Résultat :", division(a, b))
    else:
        print("Opération inconnue")