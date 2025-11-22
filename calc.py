
try:

    nombre1 = float(input("Vouillez saiser le 1er nombre : "))
    nombre2 = float(input("Vouillez saiser la 2eme nombre : "))
    
    print("\nOpérations disponibles :")
    print("+ : Addition")
    print("- : Soustraction") 
    print("* : Multiplication")
    print("/ : Division")
    
    operation = input("Choisissez une opération (+, -, *, /) : ")

    if operation == "+":
        resultat = nombre1 + nombre2
        print(f"\n{nombre1} + {nombre2} = {resultat}")
    
    elif operation == "-":
        resultat = nombre1 - nombre2
        print(f"\n{nombre1} - {nombre2} = {resultat}")
    
    elif operation == "*":
        resultat = nombre1 * nombre2
        print(f"\n{nombre1} * {nombre2} = {resultat}")
    
    elif operation == "/":
        if nombre2 == 0:
            print("\nErreur : Division par zéro impossible !")
        else:
            resultat = nombre1 / nombre2
            print(f"\n{nombre1} / {nombre2} = {resultat}")
    
    else:
        print("\nErreur : Opérateur invalide !")

except ValueError:
    print("\nErreur : Veuillez entrer des nombres valides !")
