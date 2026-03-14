# Exercises numbers - PYTHON

"""
Exercice 1 : Opérations mathématiques de base
● Déclarez deux variables, par exemple num1 et num2, et affectez-leur des valeurs
numériques (ex. : num1 = 10 et num2 = 5).
● Calculez leur somme, leur différence, leur produit et leur quotient.
● Affichez chacun des résultats en utilisant la fonction print().
"""


# Déclaration des variables
num1 = 10
num2 = 5

# Calculs
somme = num1 + num2
difference = num1 - num2
produit = num1 * num2
quotient = num1 / num2

# Affichage des résultats
print(f"Exercice 1:\nDes résultats pour {num1} et {num2}: ")
print("\nSomme :", somme)
print("Différence :", difference)
print("Produit :", produit)
print("Quotient :", quotient)


"""
Exercice 2 : Arrondir un nombre
● Demandez à l'utilisateur d'entrer un nombre décimal à l'aide de la fonction input() et
convertissez cette saisie en nombre (par exemple avec float()).
● Stockez la valeur dans une variable decimal_number.
● Utilisez la fonction round() pour arrondir ce nombre à l'entier le plus proche.
● Affichez le résultat en utilisant print().
"""


decimal_number = float(input("\nExercice 2:\nEntrez un nombre décimal: "))
nombre_arrondi = round(decimal_number)
print(f"Le number arrondit de {decimal_number}: {nombre_arrondi}")


"""
Exercice 3 : Conversion de chaîne en nombre
● Demandez à l'utilisateur d'entrer un nombre sous forme de chaîne en utilisant input().
● Stockez cette saisie dans une variable string_number.
● Convertissez cette chaîne en nombre à l'aide de float() (ou int() si approprié).
● Affichez le type et la valeur obtenus en utilisant print() (par exemple avec type()).
"""


string_number = input("\nExercice 3:\nEntrez un nombre sous forme de chaîne: ")
number = float(string_number)


"""
Exercice 4 : Nombre aléatoire
● Importez le module random.
● Générez un nombre aléatoire entier entre 1 et 100 à l'aide de random.randint(1,
100).
● Stockez ce résultat dans une variable random_number.
● Affichez le nombre généré avec print().
"""


# Importer le module random
import random

# Générer un nombre aléatoire entier entre 1 et 100
random_number = random.randint(1, 100)

# Afficher le nombre généré
print("\nExercice 4:\nNombre aléatoire entre 1 et 100 :", random_number)


"""
Exercice 6 : Calcul de la puissance d'un nombre
● Déclarez deux variables, par exemple base et exponent, et affectez-leur des valeurs
numériques.
● Calculez la puissance en élevant base à exponent à l'aide de l'opérateur ** ou de la
fonction pow().
● Affichez le résultat avec print().
"""


base = 4
exponent = 2

puissance = base ** exponent
puissance2 = pow(base, exponent)

print(f"\nExercice 6:\nPuissance (**) : {puissance}")
print(f"Puissance (pow) : {puissance2}")


"""
Exercice 7 : Trouver le plus grand nombre
● Déclarez trois variables, par exemple a, b et c, et affectez-leur des valeurs numériques.
● Utilisez la fonction max() pour déterminer le plus grand des trois nombres.
● Affichez le nombre le plus élevé à l'aide de print().
"""


# Déclaration des trois variables
a = 15
b = 8
c = 23

# Détermination du plus grand nombre
plus_grand = max(a, b, c)

# Affichage du résultat
print(f"\nExercice 7:\nLe plus grand nombre entre {(a, b, c)} est : {plus_grand}")


"""
Exercice 8 : Formater un nombre avec deux décimales
● Demandez à l'utilisateur d'entrer un nombre décimal en utilisant input() et
convertissez-le en float().
● Stockez cette valeur dans une variable decimal_number.
● Formatez le nombre pour afficher exactement deux décimales (par exemple, à l'aide
d'un f-string comme f"{decimal_number:.2f}" ou avec la méthode format()).
● Affichez le résultat en utilisant print().
"""


# Demander à l'utilisateur d'entrer un nombre décimal
decimal_number = float(input("\nExercice 8:\nEntrez un nombre décimal : "))

# Méthode 1 : Formater avec un f-string
formatted_number = f"{decimal_number:.2f}"
print("\nNombre formaté (f-string) :", formatted_number)

# Méthode 2 : Formater avec la méthode format()
formatted_number2 = "{:.2f}".format(decimal_number)
print("Nombre formaté (méthode format) :", formatted_number2)


"""
Exercice 9 : Vérification si un nombre est entier
● Demandez à l'utilisateur d'entrer un nombre via input() et convertissez-le en
float().
● Stockez cette valeur dans une variable user_number.
● Vérifiez si ce nombre est entier en utilisant la méthode is_integer() (exemple :
user_number.is_integer()).
● Affichez le résultat (True ou False) avec print().
"""

# Demander à l'utilisateur d'entrer un nombre
user_number = float(input("\nExercice 9:\nEntrez un nombre : "))

# Vérifier si le nombre est entier
est_entier = user_number.is_integer()

# Afficher le résultat
print("Ce nombre est-il entier ?", est_entier)


"""
Exercice 10 : Calcul de la racine carrée
● Demandez à l'utilisateur d'entrer un nombre positif en utilisant input() et
convertissez-le en float().
● Stockez cette valeur dans une variable positive_number.
● Importez le module math et utilisez la fonction math.sqrt() (ou l'opérateur **0.5)
pour calculer la racine carrée du nombre.
● Affichez le résultat en utilisant print().
"""


# Demander à l'utilisateur d'entrer un nombre positif
positive_number = float(input("\nExercice 10:\nEntrez un nombre positif : "))

# Méthode 1 : avec le module math
import math
racine_math = math.sqrt(positive_number)
print(f"\nRacine carrée (math.sqrt) : {racine_math:.2f}")

# Méthode 2 : avec l'opérateur **
racine_operateur = positive_number ** 0.5
print(f"Racine carrée (opérateur **) : {racine_operateur:.2f}")

print("\nFIN\n")