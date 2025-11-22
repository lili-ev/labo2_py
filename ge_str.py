
def demander_age():
    while True: 
        try:
            age = int(input("Quel âge as-tu ? "))
            if age < 0:
                print("L'âge ne peut pas être négatif !")
                continue
            elif age > 120:
                print("vérifie ta saisie !")
                continue
            return age
        except ValueError:
            print("Saisie invalide.")

def demander_taille():
    while True:
        try:
            taille = float(input("Quelle est ta taille en mètres ? "))
            if taille <= 0 or taille > 3:
                print("Taille invalide (entre 0.5 et 3 m)")
                continue
            return round(taille, 2)  
        except ValueError:
            print("Saisie invalide. Merci d'entrer un nombre.")


age = demander_age()
taille = demander_taille()

print(f"\nRésumé :")
print(f"Âge : {age} ans")
print(f"Taille : {taille} m")
print(f"Dans 10 ans, tu auras {age + 10} ans")