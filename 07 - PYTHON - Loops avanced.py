# Exercices Python : boucles, fonctions, dictionnaires et exceptions

""" Objectifs: Dans ces exercices vous allez pratiquer :
- la recherche dans une liste
- les boucles while et for
- l’utilisation de break et else
- les fonctions
- les dictionnaires
- la gestion des erreurs (try/except)"""

# Exercice 1: Recherche dans une liste:

print("\nExercice 1:\n")

monTableau = [1, 2, 3, 4, 5, 6, 7]
valeur = 5

# Recherche simple avec un booléen
trouveBoolean = False
indice = 0

while indice < len(monTableau):
    if monTableau[indice] == valeur:
        trouveBoolean = True
    indice += 1

print(trouveBoolean)


# Fonction qui cherche une valeur dans une liste
def chercheEtTrouve(liste, val):
    indice = 0

    while indice < len(liste):
        if liste[indice] == val:
            return True
        indice += 1

    return False

print(chercheEtTrouve(monTableau, valeur))


# Recherche avec break
indice = 0
while indice < len(monTableau):
    if monTableau[indice] == valeur:
        print("trouvé")
        break
    indice += 1
else:
    print("non trouvé")


# Exercice 2: mot de passe avec nombre limité d’essais:
""" Le code secret est "Python123". 
L'utilisateur a 3 essais pour le trouver.

Utilise une boucle for sur un range.
Si l'utilisateur saisit le bon mot de passe,
affiche "Accès autorisé" et arrête la boucle avec break.
Si la boucle se termine sans que l'utilisateur ait trouvé 
(les 3 essais sont épuisés),
utilise le else de la boucle pour 
afficher "Compte bloqué : trop de tentatives". """


print("\nExercice 2:")

# avec break
def verifierMotDePasse():
    codeSecret = "Python123"  # Mot de passe correct

    # Boucle avec 3 tentatives
    for tentative in range(3):
        userInput = input("\nVotre mot de passe : ")  # Demande le mot de passe

        # Vérifie si le mot de passe est correct
        if userInput == codeSecret:
            print("Accès autorisé")
            break  # On sort de la boucle si le mot de passe est correct

    # Le else du for s'exécute seulement si aucun break n'a été exécuté
    else:
        print("Compte bloqué : trop de tentatives")


# Appel de la fonction
verifierMotDePasse()

# avec return
def verifierMotDePasse():
    codeSecret = "Python123"

    for tentative in range(3):
        userInput = input("\nVotre mot de passe : ")

        if userInput == codeSecret:
            print("Accès autorisé")
            return True

    print("Compte bloqué : trop de tentatives")
    return False

resultat = verifierMotDePasse()
print(resultat)

# break + return
# Ici, break sort de la boucle, et return renvoie le résultat de la fonction.
def verifierMotDePasse():
    codeSecret = "Python123"
    succes = False

    for tentative in range(3):
        userInput = input("\nVotre mot de passe : ")

        if userInput == codeSecret:
            print("Accès autorisé")
            succes = True
            break   # on sort de la boucle

    if not succes:
        print("Compte bloqué : trop de tentatives")

    return succes   # la fonction retourne le résultat


resultat = verifierMotDePasse()
print("Résultat :", resultat)

# Exercice 3: Dictionnaires:
""" # Création d'un dictionnaire
    # Un dictionnaire contient des paires : clé → valeur """

print("\nExercice 3:\n")

monDico = {
    "livre": ("grand", "petit"),    # clé "livre" avec un tuple de deux valeurs
    "crayon": ("papier", "bille")   # clé "crayon" avec un tuple de deux valeurs
}

# Affiche toutes les clés du dictionnaire
print("clé: ")

for cle in monDico:
    print(cle)

# Affiche toutes les valeurs
print("\nvaleur: ")

for valeur in monDico.values():
    print(valeur)

# Affiche les clés et les valeurs
print("\ncle, valeur: ")

for cle, valeur in monDico.items():
    print(cle, valeur)


# Exercice 4: Recherche d’une valeur dans une liste
""" Objectif: Écrire une fonction qui vérifie si une valeur existe dans une liste.

Consigne:
- Crée une liste qui contient plusieurs éléments de types différents.
- Choisis une valeur à chercher dans cette liste.

- Écris une fonction chercheEtTrouve(liste, val) qui :
--- parcourt la liste avec une boucle while,
--- compare chaque élément avec la valeur recherchée,
--- retourne True si la valeur est trouvée,
--- retourne False si la valeur n’est pas dans la liste.

- Appelle la fonction et affiche le résultat avec print(). """


print("\nExercice 4:\n")

# Liste contenant différents types de valeurs
monTableau = [1, 2, 3, "a", 5, 6]

# Valeur que l'on veut chercher dans la liste
valeur = "a"


# Fonction qui cherche une valeur dans une liste
def chercheEtTrouve(liste, val):
    trouvéBoolean = False  # Variable qui indique si la valeur est trouvée
    indice = 0             # Index pour parcourir la liste

    # Parcours de la liste
    while indice < len(liste):
        if liste[indice] == val:   # Si la valeur correspond
            trouvéBoolean = True
            return trouvéBoolean   # On retourne True immédiatement
        indice += 1                # On passe à l'élément suivant

    # Si la valeur n'est pas trouvée
    return trouvéBoolean


# Appel de la fonction et affichage du résultat
print(chercheEtTrouve(monTableau, valeur))



# Exercice 5: Comprendre while et else
""" Objectif: Comprendre comment fonctionne la structure while ... else en Python.

Consigne:
- Crée une liste contenant plusieurs éléments.
- Choisis une valeur à rechercher dans cette liste.

- Écris une fonction beauTrouve(liste, val) qui :
--- parcourt la liste avec une boucle while,
--- utilise break si la valeur est trouvée,
--- utilise else de la boucle while si la valeur n’est pas trouvée.

La fonction doit retourner :
- "trouvé" si la valeur est dans la liste,
- "Non trouvé" sinon. """


print("\nExercice 5:\n")

# comprendre While, Else
monTableau = [1, 2, 3, [1,2], 5, 6]
valeur = [1,2]

# Fonction qui cherche une valeur dans une liste
def beauTrouve(liste, val):
    indice = 0

    # Parcours de la liste
    while indice < len(liste):
        if liste[indice] == val:   # Si la valeur est trouvée
            break                  # On sort de la boucle
        indice += 1

    # Ce bloc s'exécute seulement si la boucle se termine
    # sans passer par break
    else:
        return "Non trouvé"

    # Si break a été exécuté
    return "trouvé"

# Appel de la fonction
print(beauTrouve(monTableau, valeur))


# Exercice 6: vérifier un mot de passe
""" Objectif: Écrire une fonction qui demande à l’utilisateur de choisir un mot de passe fort.

Un mot de passe est considéré comme fort si :
- il contient au moins 8 caractères
- il contient des lettres
- il contient au moins un chiffre ou un caractère spécial

Consigne:
- Écris une fonction demanderMotDePasse().
- La fonction doit demander un mot de passe à l’utilisateur.
- Tant que le mot de passe n’est pas assez fort, le programme doit redemander une saisie.

Quand le mot de passe est valide, le programme l’affiche. """


print("\nExercice 6:\n")

# Fonction qui demande un mot de passe valide
def demanderMotDePasse():

    essais = 5          # nombre maximum d'essais
    tentatives = 0      # compteur de tentatives

    # boucle pour demander le mot de passe
    while tentatives < essais:
        motDePasse = input("Entrez un nouveau mot de passe : ")

        # mot de passe valide : au moins 8 caractères et contient un symbole
        if len(motDePasse) > 7 and not motDePasse.isalnum():
            print("Mot de passe accepté :", motDePasse)
            break

        tentatives += 1
        print("Mot de passe trop faible, recommence.")

    # exécuté si la boucle se termine sans break
    else:
        print("Nombre d'essais épuisés")


# appel de la fonction
demanderMotDePasse()



# Exercice 7: Gestion des exceptions (try / except / finally)
""" Objectif: Comprendre comment gérer les erreurs dans un programme Python avec try, except et finally.

Consigne:
- Écris un programme qui tente d’effectuer une division entre deux variables.
- Utilise un bloc try pour exécuter l’opération.
- Si une erreur de division par zéro se produit, affiche le message :
  error divide by zero """


print("\nExercice 7:\n")

a = 10
b = "a"   # Ici b est une chaîne de caractères

try:
    print(a/b)   # Tentative de division
except ZeroDivisionError:
    # Erreur si on divise par zéro
    print("error divide by zero")
except:
    # Capture toutes les autres erreurs
    print("error")
finally:
    # Ce bloc s'exécute toujours
    print("c'est la fin")



# Exercice 8 : Boucle for avec différents types de données
""" Objectif: Comprendre comment utiliser la boucle for avec :
- range
- une chaîne de caractères
- un tuple
- une liste
- enumerate

Consigne:
Observe les boucles suivantes et explique ce que le programme affiche. """


print("\nExercice 8:\n")

# Utilisation de range
print("range(0,3,1):")
for contenu in range(0,3,1):
    print(contenu)

print("\nrange(0,3):")
for contenu in range(0,3):
    print(contenu)

print("\nrange(3):")
for contenu in range(3):
    print(contenu)

# Parcours d’une chaîne de caractères
print("\ncontenu in 'coucou':")

for contenu in "coucou":
    print(contenu)

# Parcours d’un tuple
print("\ncontenu in (1,2,'a'):")

for contenu in (1,2,"a"):
    print(contenu)

# Parcours d’une tuplle contenant des listes
print("\ni in ([1,2],[2,3]):")

for i in ([1,2],[2,3]): 
    print(i)    

# Liste de tuples
print("\ncontenu in [(1,2),(2,3),(3,4)]:")

for contenu in [(1,2),(2,3),(3,4)]:
    print(contenu)

# Utilisation de enumerate
print("\nenumerate:")

for indice, contenu in enumerate([[1,2],[2,3],[3,4]]):
    print(indice, contenu)


# Exercice 9: Comprendre for ... else
""" Objectif: Comprendre comment fonctionne la structure for ... else en Python.

Consigne:
Observe le programme suivant et détermine ce qu’il affiche dans la console. """


print("\nExercice 9:\n")

for indice in range(3):
    if  indice > 2:
        break
    print(indice)
else:
    print("toto")


# Exercice 10 : Recherche d’un multiple avec for ... else
""" Objectif: Comprendre l’utilisation de for, break et else pour rechercher 
une valeur dans une suite de nombres.

Consigne:
Observe le programme suivant et détermine ce qu’il affiche dans la console. """


print("\nExercice 10:\n")

multiple =7
for indice in range(2,12,2):
    print(indice)
    if indice % 7 == 0:
        print(f"mult de {multiple} trouvé")
        break
else:
    print(f"mult de {multiple} non trouvé")

print("\nFIN\n")