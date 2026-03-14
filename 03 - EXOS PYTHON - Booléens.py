# Exercises Booléens - PYTHON

"""
1. Filtrer les valeurs truthy d’une liste
● Créez une liste mixed_values contenant ceci : [5, -3, “hello”, None, True, False, ()]
● Parcourez la liste et construisez une nouvelle liste ne contenant que les éléments dont
la valeur booléenne est True.
● Affichez la liste finale.
"""

# Liste initiale
mixed_values = [5, -3, "hello", None, True, False, ()]

# Filtrer les valeurs "truthy" (celles qui évaluent à True dans un contexte booléen)
#truthy_values = [x for x in mixed_values if x]
truthy_values = []
for x in mixed_values:
    if x:
        truthy_values.append(x)

# Afficher la liste finale
print("Exercice 1:\nValeurs truthy :", truthy_values)

# Résultat attendu : [5, -3, "hello", True] 
# (car None, False et () sont "falsy").


"""
2. Vérification any() et all()
● Créez une liste de valeurs booléennes, par exemple [True, True, False, True].
● Affichez le résultat de all() appliqué à cette liste (vrai si tous les éléments sont True).
● Affichez le résultat de any() appliqué à cette même liste (vrai si au moins un élément
est True).
● Modifiez la liste et observez les changements de résultat.
"""

listeBool = [True, True, False, True]

# True si tous les élements sont True
print("\nExercice 2:\nall() :", all(listeBool))          #False

# True si au moins un élement est True
print("any() :", any(listeBool))          #True


"""
3. Vérification de clé dans un dictionnaire
● Créez un dictionnaire user contenant par exemple les clés "name", "age":
{“name”: “Henrique”, “age”, 37}
● Vérifiez si la clé "email" existe dans le dictionnaire.
○ Si elle n’existe pas, ajoutez-la avec la valeur "inconnu".
● Affichez ensuite le dictionnaire mis à jour.
"""

user = {"name": "Henrique", "age": 37}

if "email" not in user:
    user["email"] = "inconnu"

print(f"\nExercice 3:\n {user}")


"""
4. Comparaison de types
Définissez deux variables :
x = 42
y = "42"
● Vérifiez si x == y.
● Vérifiez si type(x) == type(y).
● Expliquez pourquoi x == y peut être différent de type(x) == type(y) dans votre code.
"""

print("\nExercice 4:\n")

x = 42
y = "42"

print(type(x))
print(type(y))

print(x == y)               #Compare les valeurs
print(type(x) == type(y))   #Compare les types

# Résultat:
# <class 'int'>
# <class 'str'>
# False
# False


"""
5. Opération de court-circuit avec and et or
Créez deux fonctions très simples :
def f1():
print("f1 exécutée")
return True
def f2():
print("f2 exécutée")
return False
1. Évaluez f1() and f2(). Observez l’ordre d’exécution des print.
2. Évaluez f1() or f2(). Comparez avec le cas précédent.
3. Expliquez le phénomène de court-circuit en Python.
"""


print("\nExercice 5:\n")

def f1():
    print("f1 exécutée")
    return True

def f2():
    print("f2 exécutée")
    return False

print(f1() and f2())
print(f1() or f2())

# Résultat:

# and:
# f1 exécutée
# f2 exécutée
# False

# or:
# f1 exécutée
# True


"""
6. Vérification de saisie utilisateur
● Demandez à l’utilisateur de saisir un nombre (convertissez avec int() ou float()).
● Si le nombre saisi est falsy (dans le cas d’un 0 saisi, par exemple), affichez "Vous
avez saisi 0, c'est falsy.".
● Sinon, affichez "Vous avez saisi une valeur non nulle, c'est truthy.".
"""

print("\nExercice 6:\n")

nombre = float(input("Entrez un nombre: "))

if not nombre:
    print("Vous avez saisi 0, c'est falsy.")
else:
    print("Vous avez saisi une valeur non nulle, c'est truthy.")


print("\n=============================================================") 

print("\nOpérateur 'and':\n") 

print(True and True)    # True
print(True and False)   # False
print(False and True)   # False
print(False and False)  # False

print("\nOpérateur 'or':\n") 

print(True or True)     # True
print(True or False)    # True
print(False or True)    # True
print(False or False)   # False

print("\nOpérateur 'not':\n") 

print(not True)   # False
print(not False)  # True

print("\nCombinations:\n") 

print(True and not False)   # True
print(False or not False)   # True
print(not(True and True))   # False
print(not(False or False))  # True

print("\nFIN\n")