def celsius_vers_fahrenheit(celsius):
    return celsius * 9/5 + 32

def celsius_vers_kelvin(celsius):
    return celsius + 273.15

def fahrenheit_vers_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def kelvin_vers_celsius(kelvin):
    return kelvin - 273.15

def afficher_menu():
    print("CONVERTISSEUR DE TEMPÉRATURES")
    print("1. Celsius vers Fahrenheit et Kelvin")
    print("2. Fahrenheit vers Celsius et Kelvin") 
    print("3. Kelvin vers Celsius et Fahrenheit")
    print("4. Quitter le programme")

def conversion_celsius():
    try:
        celsius = float(input("Entrez la température en Celsius : "))
        fahrenheit = celsius_vers_fahrenheit(celsius)
        kelvin = celsius_vers_kelvin(celsius)
        
        print(f"\nRésultats de conversion :")
        print(f"{celsius}°C = {fahrenheit:.2f}°F = {kelvin:.2f}K")
        
    except ValueError:
        print("Erreur : Veuillez entrer un nombre valide !")

def conversion_fahrenheit():
    try:
        fahrenheit = float(input("Entrez la température en Fahrenheit : "))
        celsius = fahrenheit_vers_celsius(fahrenheit)
        kelvin = celsius_vers_kelvin(celsius)
        
        print(f"\nRésultats de conversion :")
        print(f"{fahrenheit}°F = {celsius:.2f}°C = {kelvin:.2f}K")
        
    except ValueError:
        print("Erreur : Veuillez entrer un nombre valide !")

def conversion_kelvin():
    try:
        kelvin = float(input("Entrez la température en Kelvin : "))
        celsius = kelvin_vers_celsius(kelvin)
        fahrenheit = celsius_vers_fahrenheit(celsius)
        
        print(f"\nRésultats de conversion :")
        print(f"{kelvin}K = {celsius:.2f}°C = {fahrenheit:.2f}°F")
        
    except ValueError:
        print("Erreur : Veuillez entrer un nombre valide !")

while True:
    afficher_menu()
    
    try:
        choix = input("\nChoisissez une option (1-4) : ")
        
        if choix == "1":
            conversion_celsius()
        elif choix == "2":
            conversion_fahrenheit()
        elif choix == "3":
            conversion_kelvin()
        elif choix == "4":
            print("Merci d'avoir utilisé le convertisseur !")
            break
        else:
            print("Option invalide ! Veuillez choisir entre 1 et 4.")
            
    except Exception as e:
        print(f"Une erreur inattendue s'est produite : {e}")