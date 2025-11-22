
texte = input("Entrez un mot ou une phrase : ")

longueur = len(texte)
maj = texte.upper()
minuscule = texte.lower()
inverse = texte[::-1]

print(f"Longueur : {longueur}")
print(f"En majuscules : {maj}")
print(f"En minuscules : {minuscule}")
print(f"Inversé : {inverse}")
net = texte.replace(" ", "").lower()

if net == net[::-1]:
    print("C'est un palindrome")
else:
    print("Ce n'est pas un palindrome")
