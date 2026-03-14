# Fonctions récursives
""" Pensez toujours à :
1. La condition d'arrêt ;
2. La réduction du problème ;
3. La combinaison des résultats. """


# Exercice 2 : La Somme Profonde
""" Objectif : Calculer la somme totale de tous les nombres présents 
dans une structure de listes imbriquées.

Le Problème :
La fonction sum() de Python s'arrête au premier niveau. Si vous lui donnez [1, [2, 3]], elle
provoquera une erreur. Vous devez créer une version "intelligente" qui descend dans chaque
sous-liste pour y trouver les nombres.

Consignes :
1. Créez une fonction somme_profonde(donnees).
2. Elle doit parcourir chaque élément. Si c'est un nombre, elle l'ajoute au total. Si c'est une
liste, elle doit "fouiller" à l'intérieur.

2 Exemples attendus :
monTest3 = [10, [20, 30], [[5], 5]]
print(somme_profonde(monTest3)) # Doit afficher : 70

essayez avec monTest4 = [1, [[2, 3]],[[[4, 5], 6]], 7,[8]] # Doit afficher : 36

💡 Indices :
● Le Cas de Base : 
  Si la liste est vide, la somme est 0. 
● La Réduction : 
  La somme totale est égale à (la valeur du premier élément) + (la somme du
  reste).
● Attention : 
  Si le premier élément est lui-même une liste, sa "valeur" est le résultat d'un appel récursif !

Vous pouvez tenter de dérécursiver cet exercice mais c’est complexe, on ne corrigera pas sa
dérécursivité. """


print("\nExercice récursif : La Somme Profonde:\n")

def somme_profonde(donnees):
    if not donnees:
        return 0   # cas de base : liste vide

    premier = donnees[0]
    reste = donnees[1:]

    if isinstance(premier, list):
        return somme_profonde(premier) + somme_profonde(reste)
    else:
        return premier + somme_profonde(reste)


monTest3 = [10, [20, 30], [[5], 5]]
monTest4 = [1, [[2, 3]], [[[4, 5], 6]], 7, [8]]

print(somme_profonde(monTest3))  # 70
print(somme_profonde(monTest4))  # 36


# version itérative : utilisation d'une variable temp et d'une boucle while

print("\nVersion itérative:\n")

def somme_profonde_iteratif(donnees):
    somme = 0
    temp = list(donnees)   # copie de la liste

    while temp:
        element = temp.pop(0)   # prend le premier élément

        if isinstance(element, list):
            temp = element + temp   # ajoute la sous-liste au début
        else:
            somme += element        # ajoute le nombre à la somme

    return somme


monTest3 = [10, [20, 30], [[5], 5]]
monTest4 = [1, [[2, 3]], [[[4, 5], 6]], 7, [8]]

print(somme_profonde_iteratif(monTest3))  # 70
print(somme_profonde_iteratif(monTest4))  # 36


print("\nFIN\n")