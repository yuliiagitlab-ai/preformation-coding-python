# Fonctions récursives
""" Pensez toujours à :
1. La condition d'arrêt ;
2. La réduction du problème ;
3. La combinaison des résultats. """


# Exercice 1 : L'Aplatisseur de Listes
""" Objectif : Écrire une fonction récursive qui transforme une liste 
contenant d'autres listes en une seule liste "plate".

En Python, il est facile de parcourir une liste simple. 
Mais comment faire quand une liste contient elle-même des listes, 
qui en contiennent d'autres, sur une profondeur inconnue ?
Exemple : [1, [2, 3], [[4, 5], 6], 7]

Consignes :
1. Créez une fonction aplatir(liste imbriquée).
2. Elle doit renvoyer une nouvelle liste contenant tous les éléments un par un.
3. Contrainte : Interdiction d'utiliser des bibliothèques externes (comme NumPy). 
Vous devez utiliser la récursion.

2 Exemples attendus :
monTest1 = [1, [2, 3], [[4, 5], 6], 7]
print(aplatir(monTest1)) # Doit afficher : [1, 2, 3, 4, 5, 6, 7]

essayez aussi avec monTest2 = [1, [[2, 3]],[[[4, 5], 6]], 7,[8]] # Doit afficher : [1, 2, 3, 4, 5, 6, 7, 8]
Ne tentez pas de dérécursiver cet exercice.

💡 Indices :
● Pour savoir si un élément est une liste, utilisez : isinstance(element, list).
● Si l'élément est une liste, appelez aplatir() dessus.
● Si l'élément est un nombre, ajoutez-le simplement à votre résultat. """

print("\nExercice récursif : L'Aplatisseur de Listes:")

def aplatir(liste):
    resultat = []

    for element in liste:
        if isinstance(element, list):        # si l'élément est une liste
            resultat += aplatir(element)     # appel récursif
        else:
            resultat.append(element)         # ajouter l'élément simple

    return resultat

monTest1 = [1, [2, 3], [[4, 5], 6], 7]
monTest2 = [1, [[2, 3]],[[[4, 5], 6]], 7,[8]]

print("\nmonTest1:")
print(aplatir(monTest1))

print("\nmonTest2:")
print(aplatir(monTest2))


# version itérative : utilisation d'une variable temp et d'une boucle while

print("\nVersion itérative:")

def aplatir_iteratif(liste):
    resultat = []
    temp = list(liste)   # copie de la liste

    while temp:                         # while len(pile) > 0: (la meme chose)
        element = temp.pop(0)

        if isinstance(element, list):   # si c'est une liste
            temp = element + temp       # ajouter les éléments au début
        else:
            resultat.append(element)    # ajouter l'élément simple

    return resultat

print("\nmonTest1:")
print(aplatir(monTest1))

print("\nmonTest2:")
print(aplatir(monTest2))

print("\nFIN\n")