# Exercice 1: Vérifier un prénom saisi par l’utilisateur
""" Objectif: Créer un programme qui demande à l’utilisateur d’écrire son prénom 
et qui continue à redemander tant que le prénom n’est pas valide.

Un prénom est considéré comme valide si :
- il contient plus de 3 caractères
- il contient uniquement des lettres

Consigne:
Écris un programme qui demande un prénom à l’utilisateur.
Tant que le prénom est trop court ou contient des caractères non alphabétiques, 
le programme doit redemander une saisie.
Quand le prénom est valide, le programme affiche un message de bienvenue.

Refais ensuite le même exercice :
- avec une boucle while
- avec une boucle while True et break
- avec une fonction
"""

print("\nExercice 1:\n")

# Version 1 : boucle while:

# On définit la longueur minimale demandée
longueur_minimale = 3

# On demande une première saisie
prenom = input("Écris ton prénom : ")

# La boucle continue tant que le prénom n'est pas valide
# Condition de validité :
# - longueur strictement supérieure à 3
# - seulement des lettres
while len(prenom) <= longueur_minimale or not prenom.isalpha():
    print("Prénom invalide. Réessaie.")
    prenom = input("Écris ton prénom : ") # On répète la commande input(), ce n'est donc pas la solution la plus propre.

# Ce message s'affiche seulement quand le prénom est valide
print(f"Version 1: Coucou {prenom}")


# Version 2 : avec while True et break:

# On définit la longueur minimale demandée
longueur_minimale = 3

# Boucle infinie
while True:
    prenom = input("Écris ton prénom : ")

    # Si le prénom est valide, on sort de la boucle
    if len(prenom) > longueur_minimale and prenom.isalpha():
        break

    # Ce message s'affiche si la saisie est incorrecte
    print("Prénom invalide. Réessaie.")

# Après le break, on arrive ici
print(f"Version 2: Coucou {prenom}")


# Version 3 : avec une fonction:

def demander_prenom(longueur_minimale: int) -> str:
    """
    Demande un prénom à l'utilisateur jusqu'à obtenir
    une saisie valide.

    Un prénom valide :
    - contient plus de 'longueur_minimale' caractères
    - contient uniquement des lettres
    """

    prenom = input("Écris ton prénom : ")

    while len(prenom) <= longueur_minimale or not prenom.isalpha():
        print("Prénom invalide. Réessaie.")
        prenom = input("Écris ton prénom : ")

    return prenom


# Appel de la fonction
prenom_valide = demander_prenom(3)
print(f"Version function: Coucou {prenom_valide}")



# Exercice 2: L'énigme du while True
""" Objectif : Comprendre le flux de contrôle avec break."""

print("\nExercice 2:\n")

while True:
    mot = input("Tapez 'STOP': ")
    if mot == "STOP":
        break
    print("Raté !")  # ne s'exécute pas si on tape STOP
print("Fin du programme")

# Si l'utilisateur tape "HELLO", que se passe-t-il ?
""" if mot == "STOP": est fausse. Donc l'instruction break n'est pas exécutée."""
""" Le programme affiche "Raté !" et la boucle while True recommence. """
# Quelle instruction permet de sortir de la boucle "infinie" ?
""" L'instruction qui permet de sortir de la boucle est : break """
# Pourquoi le print("Fin du programme") n'est-il jamais indenté sous le if ?
""" Parce que ce print doit s'exécuter après la sortie de la boucle. """
""" S'il était indenté sous le if, il ferait partie du bloc conditionnel. """
""" En le laissant en dehors de la boucle, il s'exécute seulement une fois que la boucle est terminée."""



# Exercice 3: Vérifier un mot de passe
""" Objectif:
Écrire une fonction qui demande à l’utilisateur de choisir un mot de passe fort.

Un mot de passe est considéré comme fort si :
- il contient au moins 8 caractères
- il contient des lettres
- il contient au moins un chiffre ou un caractère spécial 

Consigne:
- Écris une fonction passwordStrong().
- La fonction doit demander un mot de passe à l’utilisateur.
- Tant que le mot de passe n’est pas assez fort, le programme doit redemander une saisie.
- Quand le mot de passe est valide, le programme l’affiche. """

print("\nExercice 3:\n")

def passwordStrong():
    # Boucle infinie pour demander le mot de passe
    while True:
        password = input("Choisisez un mot cle fort:")

        # Vérifie les conditions
        if (len(password) >= 8) and not(password.isalpha()) and not(password.isnumeric()):
            break
        print("Mot de passe trop faible, recommence.")
    print("Mot de passe accepté :", password)

# Appel de la fonction:
passwordStrong()

print("\nFIN\n")