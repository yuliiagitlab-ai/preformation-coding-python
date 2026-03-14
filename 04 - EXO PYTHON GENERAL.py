# Exercises general - PYTHON

"""
1. Manipulation et conversion de variables:

1. Déclarez deux variables : x (entier) et y (chaîne de caractères représentant un nombre,
ex. "25").
2. Convertissez y en entier et stockez le résultat dans une nouvelle variable z.
3. Affichez la somme de x et z.
4. Convertissez cette somme en chaîne de caractères et stockez-la dans une variable
result_str.
5. Affichez le type de result_str pour vérifier qu’il s’agit bien d’une chaîne.
Objectifs : manipulation de types (int, str), conversion, print().
"""

print("\nExercice 1:\n")

x = 28
y = "25"

z = int(y)
somme = x + z

result_str = str(somme)

print(type(result_str))


"""
2. Test de vérités et comparaisons:

1. Déclarez trois variables : a = 10, b = 20, c = 10.

2. Utilisez des opérateurs de comparaison pour vérifier :
○ Si a est inférieur à b.
○ Si a est égal à c.
○ Si b est différent de c.

3. Affichez les résultats de ces comparaisons (des booléens True ou False).

4. À l’aide des opérateurs and, or, not, créez et printez différentes expressions logiques.
○ Est-ce que a est égal à c et b est plus grand c ?
○ Est-ce que b est plus petit que a ou c est égal à b ?
○ Le contraire de “est-ce que a est plus petit que b” ?

Objectifs : opérateurs de comparaison, booléens, and, or, not.
"""


print("\nExercice 2:\n")

a = 10
b = 20
c = 10

print(a < b)     # a est inférieur à b
print(a == c)    # a est égal à c
print(b != c)    # b est différent de c

print("")

print(a == c and b > c)   # True and True → True
print(b < a or c == b)    # False or False → False
print(not(a < b))         # not(True) → False



"""
3. Listes et boucles for:

1. Créez une liste fruits = ["pomme", "banane", "cerise", "fraise"].
2. Parcourez cette liste avec une boucle for et affichez chaque fruit.
3. Ajoutez un if dans la boucle pour vérifier si le fruit est "cerise". Si oui, affichez un
message spécifique : "Voici la cerise!".
4. Après la boucle, utilisez un else sur la boucle for pour afficher "Fin de la liste
des fruits.".

Objectifs : liste, boucle for, condition dans une boucle, else après un for.
"""


print("\nExercice 3:\n")

fruits = ["pomme", "banane", "cerise", "fraise"]

for fruit in fruits:
    print(fruit)

    if fruit == "cerise":
        print(" ==> Voici la cerise!")
else:
    print("\nFin de la liste des fruits.")


"""
4. Conditions avec if / elif / else:

1. Demandez à l’utilisateur de saisir un nombre (convertissez-le en int).
2. Si le nombre est strictement supérieur à 100, affichez "Le nombre est grand".
3. Sinon s’il est entre 50 et 100 inclus, affichez "Le nombre est moyen".
4. Sinon s’il est strictement inférieur à 50 et non négatif, affichez "Le nombre est petit".
5. Sinon, affichez "Le nombre est négatif ou nul".

Objectifs : input(), int(), if/elif/else, comparaisons multiples.
"""


print("\nExercice 4:\n")

userInput = int(input("Saisez un nombre: "))

if userInput > 100:
    print("Le nombre est grand")
elif userInput >= 50 and userInput <= 100:
    print("Le nombre est moyen")
elif userInput < 50 and userInput > 0:
    print("Le nombre est petit")
else:
    print("Le nombre est négatif ou nul")


# Deuxième version (style Python):

if userInput > 100:
    print("Le nombre est grand")

elif 50 <= userInput <= 100:
    print("Le nombre est moyen")

elif 0 < userInput < 50:
    print("Le nombre est petit")

else:
    print("Le nombre est négatif ou nul")


# Troisième version (la version la plus propre en Python):

if userInput > 100:
    print("Le nombre est grand")
elif userInput >= 50:
    print("Le nombre est moyen")
elif userInput >= 0:
    print("Le nombre est petit")
else:
    print("Le nombre est négatif ou nul")


"""
5. Dictionnaire et accès aux valeurs:

1. Créez un dictionnaire person contenant "prenom", "nom", et "age".
2. Affichez le prénom stocké dans person.
3. Vérifiez si la clé "ville" existe dans le dictionnaire :
○ Si elle n’existe pas, ajoutez {"ville": "Inconnue"} au dictionnaire.
4. Affichez le dictionnaire complet et sa longueur (len(person)).

Objectifs : dictionnaire, accès et ajout de clés, in pour vérifier l’existence d’une clé.
"""

print("\nExercice 5:\n")

person = {"prenom": "John", "nom": "Johnson", "age": "34"}

print(f"Nom de person est: {person["prenom"]}")


"""
6. Tuples et immuabilité:

1. Créez un tuple mes_jours = ("lundi", "mardi", "mercredi").
2. Tentez de modifier l’élément à l’index 0 pour voir ce qui se passe (en commentaire,
expliquez pourquoi c’est impossible).
3. Parcourez le tuple avec une boucle for et affichez chaque élément.
4. Déclarez une nouvelle variable mes_jours_modifies qui contiendra un nouveau
tuple où vous ajoutez "jeudi".

Objectifs : tuples, immuabilité, boucle for.
"""


print("\nExercice 6:\n")

# Créer un tuple
mes_jours = ("lundi", "mardi", "mercredi")

# Impossible de modifier un tuple (les tuples sont immuables)
# mes_jours[0] = "dimanche"  # Cela provoquera une erreur parce que les tuples sont immuables

# Parcourir le tuple avec une boucle for
for jour in mes_jours:
    print(jour)

# Créer un nouveau tuple avec un élément supplémentaire
mes_jours_modifies = mes_jours + ("jeudi",)

print(mes_jours_modifies)


"""
7. Sets et opérations de base:

1. Créez un set mes_fleurs = {"rose", "tulipe", "orchidée"}.
2. Ajoutez une fleur, par exemple "lys".
3. Supprimez "tulipe" du set.
4. Affichez le set avant et après chaque modification.
5. Vérifiez si "rose" est dans mes_fleurs et affichez un message approprié.

Objectifs : sets, ajout et suppression d’éléments, vérification d’appartenance (in).
"""


print("\nExercice 7:\n")

# Créer un set
mes_fleurs = {"rose", "tulipe", "orchidée"}

# Afficher le set initial
print(f"Set initial: \n{mes_fleurs}")

# Ajouter une fleur
mes_fleurs.add("lys")
print(f"\nAprès ajout de lys: \n{mes_fleurs}")

# Supprimer "tulipe"
mes_fleurs.remove("tulipe")
print(f"\nAprès suppression de tulipe:\n{mes_fleurs}")

# Vérifier si "rose" est dans le set
if "rose" in mes_fleurs:
    print("\nLa fleur 'rose' est dans le set.")
else:
    print("\nLa fleur 'rose' n'est pas dans le set.")



"""
8. Boucle while et continue:

1. Déclarez une variable i = 0.

2. Tant que i est strictement inférieur à 10 :
○ Affichez la valeur de i.
○ Incrémentez i de 1.
○ Si i vaut 5, affichez “le 5 a été rencontré” et sortez de la boucle

3. Utilisez un else sur la boucle while pour afficher "La boucle est terminée.".
4. Essayez bien de comprendre ce qui est affiché ou pas affiché.

Objectifs : boucle while, incrémentation, break, else sur while.
"""


print("\nExercice 8:\n")

i = 0

while i < 10:
    print(f"i = {i}")
    
    i += 1
    
    if i == 5:
        print("le 5 a été rencontré")
        break

else:
    print("La boucle est terminée.")


"""
9. Fonction avec paramètres et retour:

1. Définissez une fonction calculer_tva(prix_ht, taux_tva) qui :
○ Calcule et renvoie le prix TTC (prix avec TVA).
○ Exemple : calculer_tva(100, 21) retourne 121.0
2. Dans le corps principal de votre script :
○ Demandez à l’utilisateur de saisir un prix HT (convertissez en float) et un taux
de TVA.
○ Appelez la fonction calculer_tva et affichez le résultat.

Objectifs : création de fonction, paramètres, return, input() et conversion.
"""


print("\nExercice 9:\n")

# Définir la fonction
def calculer_tva(prix_ht, taux_tva):
    prix_ttc = prix_ht * (1 + taux_tva / 100)
    return prix_ttc

# Demander les valeurs à l'utilisateur
prix_ht = float(input("Saisissez le prix HT: "))
taux_tva = float(input("Saisissez le taux de TVA (%): "))

# Appeler la fonction
resultat = calculer_tva(prix_ht, taux_tva)

# Afficher le résultat
print("Le prix TTC est:", resultat)



"""
10. Combinaison d’opérateurs logiques:

1. Déclarez trois variables :
○ jour = "samedi"
○ meteo = "ensoleillé"
○ argent = 50 (représentant un budget).

2. Écrivez une condition qui vérifie :
○ Il fait beau et c’est le weekend (jour vaut "samedi" ou "dimanche") et vous
avez plus de 20€.
○ Si tout est vérifié, affichez "Sortie possible".
○ Sinon, affichez "Reste à la maison".

3. Améliorez la condition pour autoriser la sortie si au moins l’une des conditions est vraie :
○ Soit jour est "samedi" ou "dimanche", ou la meteo est "ensoleillé", ou
argent > 20.
○ Testez l’expression en changeant les valeurs de jour, meteo, et argent.

Objectifs : and, or, > et autres comparaisons, conditions multiples, ajustement des variables
pour tester.
"""

print("\nExercice 10:\n")

jour = "samedi"
meteo = "ensoleillé"
argent = 50

# Condition avec AND (toutes les conditions doivent être vraies)
if meteo == "ensoleillé" and (jour == "samedi" or jour == "dimanche") and argent > 20:
    print("Sortie possible")
else:
    print("Reste à la maison")

# Condition avec OR (au moins une condition doit être vraie)
if jour == "samedi" or jour == "dimanche" or meteo == "ensoleillé" or argent > 20:
    print("Sortie possible (version OR)")
else:
    print("Reste à la maison (version OR)")

print("\nFIN\n")