# révision des if, else, elif, boucles, continue et break
import math


# --- Données de base partagées ---
liste1 = ["a", "bcd", "ef", "b", "c", "de"]
liste2 = [[1, 2, 3], ["a", "b", "c"], ["alpha", "beta", "gamma"]]
cible1 = "z"
cible2 = "g"
cible3 = 2
utilisateur = "toto"
mdp = "secret"

# RETURN => uniquement dans une fonction (méthode)

# code
if cible1 == "a":
    print(f"a")
elif cible1 == "b":
    print(f"b")
else:
    print("ni a ni b")

# équivalent, mais en moins propre
if cible1 == "a":
    print(f"a")
else:
    if cible1 == "b":
        print("b")
    else:
        print("ni a ni b")
# if imbriqués
entre = input("utilisateur: ")
if entre == utilisateur:
    fdp = input("mot de passe: ")
    if fdp == mdp:
        print("authorized access: ")
    else:
        print("Mauvais mot de passe")
else:
    print("utilisateur inconnu")

# les indices
for element in range(len(liste1)):
    print("element: ",element)
# les contenues
for element in liste1:
    print("element: ", element)
# les deux à la fois
for i,j in enumerate(liste1):
    print(i,j)
# sans le 'enumerate'
i=0
for element in liste1:
    print(i, element)
    i+=1

if (len(liste1[1]) == 3 and liste1[1] == "bcd"):
    print("Brava Yuliia")
i=0
while i < len(liste1):
    if len(liste1[i]) == 1:
        i = i + 1
        continue
    i = i + 1
    print(i, liste1[i])

for i in range(len(liste1)):
    if len(liste1[i]) == 1:
        continue
    print(i, liste1[i])

# Break car je cherche une particularité
for i in range(len(liste1)):
    if len(liste1[i]) == 2:
        print(i, liste1[i])
        break

# parfois le break est present par design
i=0
while True:
    i=i+1
    if i >= cible3:
        break
print(i)

# exemple avec continue et break
while True:
    entre = input("entrez une valeur: ")
    if not entre.isalpha():
        print("Entrez des lettres")
        continue # mgt par exception
    if entre in liste1:
        print(entre)
        break # particularité trouvée
    print("Entrez le bon code")
print("fini")

# spécificité de Python
for elt in liste1:
    if elt == cible1:
        print(f"{cible1} trouvé dans {liste1}")
        break
else:
    print(f"{cible1} non trouvé dans {liste1}")

liste2 = [
    [1, 2, 3],
    ["a", "b", "c"],
    ["alpha", "beta", "gamma"]
]
cible3 = 2
fini = False
for sous_liste in liste2:
    for element in sous_liste:
        if element == cible3:
            print(f">>> {cible3} trouvé dans {sous_liste} !")
            fini = True
            break
    if fini:
        break
        print("element ", element)
    print("on est dans le premier for")

print("fini")