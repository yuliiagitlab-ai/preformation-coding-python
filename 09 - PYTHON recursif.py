# Iteratif vs Recursif:

# Iteratif - résoudre un problème en utilisant une boucle (while, for),
# où la même action est répétée plusieurs fois.

# Recursif - résoudre un problème avec une fonction
# qui s'appelle elle-même jusqu'à atteindre une condition d'arrêt.

print("\nIteratif vs Recursif:\n")

print("Le code iteratif:")

# Le code iteratif:
i = 1
while i <= 5:
    print(i)
    i = i + 1

print("\nLe code recursif:")

# Le code recursif:
def print_numbers(i):
    if i > 5:       # condition d'arrêt
        return
    print(i)        # action
    print_numbers(i + 1)  # appel récursif

print_numbers(1)

# Comment ça fonctionne:

# 1️⃣ print_numbers(1) → affiche 1
# 2️⃣ appelle print_numbers(2) → affiche 2
# 3️⃣ appelle print_numbers(3) → affiche 3
# 4️⃣ appelle print_numbers(4) → affiche 4
# 5️⃣ appelle print_numbers(5) → affiche 5
# 6️⃣ print_numbers(6) → condition i > 5 → arrêt

# Exercice 1:
""" Écrire une fonction récursive recur1(indice) qui affiche les valeurs de indice jusqu’à 1 
et retourne le nombre total d’appels récursifs. """

print("\nExercice 1:\n")

def recur1(indice):
    if (indice <= 1):
        return(indice)
    else:
        print(indice)
        return(1 + recur1(indice-1))

print(f"{recur1(17)}")


# Exercice 2:
""" Afficher un caractère sur deux d’un texte en utilisant le slicing. """

print("\nExercice 2:\n")

texte = "Python"
print(texte[::2])   # slicing : affiche un caractère sur deux du texte

# sequence[start:stop:step]
# sequence : une suite d’éléments (string, liste, tuple, etc.)

# texte = "Python"
# print(texte[0:3])   # Pyt     - caractères 0 à 2
# print(texte[1:4])   # yth     - caractères 1 à 3
# print(texte[::-1])  # nohtyP  - inverse la chaîne

# Exercice 3:
""" Écrire une fonction récursive qui inverse un texte: inverse() """

print("\nExercice 3:\n")

def inverse(texte):
    if len(texte) <= 1:
        return(texte)   # condition d'arrêt : si le texte a 1 caractère ou moins
    else:
        return(inverse(texte[1:]) + texte[0])  
        # texte[1:] - prend le texte à partir de l'indice 1 jusqu'à la fin ==>> ython
        # appel récursif : inverse le reste du texte et ajoute le premier caractère à la fin
        # (inverse(texte[1:]) + texte[0]) ==>> nohty + P

Montexte = "Python"
print(f"{inverse(Montexte)}")   # affiche le texte inversé


# Exercice 4:
""" Écrire deux fonctions qui vérifient si un texte est un palindrome : 
une version itérative et une version récursive. """

print("\nExercice 4:\n")

# version itérative
def estPalindrome (texte):
    debut = 0
    fin = len(texte)-1
    while (debut<fin):
        if texte[debut] != texte[fin]:
            return(False)   # les caractères sont différents, ce n'est pas un palindrome
        debut = debut +1    # on avance au début du mot
        fin = fin -1        # on recule à la fin du mot
    return(True)            # tous les caractères correspondent

MonTexte2 = "Ressasser"
print(f"{estPalindrome(MonTexte2.lower())}")

# version récursive
def estPalinRecur(texte):
    if len(texte) <= 1:
        return True   # condition d'arrêt : un texte vide ou d'un seul caractère est un palindrome
    else:
        if texte[0] == texte[-1]:
            return(estPalinRecur(texte[1:-1]))
            # appel récursif : on compare le reste du texte sans le premier ni le dernier caractère
        else:
            return False   # les caractères extrêmes sont différents

print(f"{estPalinRecur(MonTexte2.lower())}")



# Exercice 5:
""" Écrire une fonction lambda qui vérifie si un nombre est pair. """

print("\nExercice 5:\n")

# lambda : fonction anonyme courte définie sur une seule ligne
# fonction lambda qui vérifie si un nombre est pair
estPaire = lambda x: x%2 == 0

print(estPaire(4))  # True : 4 est pair
print(estPaire(5))  # False : 5 est impair

# donc la fonction retourne True si x est pair, sinon False



# Exercice 6:
""" Écrire une fonction fibo(m) qui calcule et retourne le m-ième nombre de la suite de Fibonacci. """

print("\nExercice 6:\n")

def fibo(m):
    if m <= 1:
        return m      # condition d'arrêt
    else:
        return fibo(m-1) + fibo(m-2)  # appel récursif
    
print(f"Le 6ᵉ nombre de Fibonacci: {fibo(6)}")   # resutat: 8

# Les nombres de Fibonacci:
# 0, 1, 1, 2, 3, 5, 8, 13, 21...
# Chaque nombre est égal à la somme des deux précédents.

print("\nFIN\n")
    
    

    