# Exercices : types, conditions, fonctions et lambda en Python
""" Objectif: Comprendre :
- les types (int, float, str, list, tuple)
- les conditions if / elif / else
- les fonctions
- la différence entre une fonction et le résultat d’un appel de fonction
- les annotations de types
- les fonctions lambda """

# Partie 1 — Conditions:

a = 5
#print(type(a))
a= 5.5
#print(type(a))
#a = 4
#a = 7
#a = 11
if (a < 5) :
    print(f"{a} est plus petit que 5")
elif (a < 10):
    print(f"{a} est plus petit que 10")
else:
    print("je ne connais pas la valeur")

b = ' a < 5 ' if a < 5 else ' a >= 5 '
print(f"{b}")


# Partie 2 — Fonction simple:

def maFonction(message):
    print(message)
    # si on oublie le return
    # alors le type de la fonction() sera None
    #return(True)
    
maFonction("coucou")

print(maFonction)
print(type(maFonction))
print(type(maFonction("toto")))
maFonction(3*5)

# Annotations
def maNouvelleFonction(a: int, b:int):
    return(a * b)

p = maNouvelleFonction(2,3)
print(type(maNouvelleFonction(2,3)))
print(p)

p = maNouvelleFonction(5,' ah ')
#  ah  ah  ah  ah  ah
print(p)
p = maNouvelleFonction(5,[[1,2,3]])
# [[1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3]]
print(p)

p = maNouvelleFonction(5,(1,2,3))
# (1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3)
print(p)

# ceci plante
# p = maNouvelleFonction("hi", "ha")
# print(p)

p = maNouvelleFonction
print(p)

#-----------------------
# fonction integré
#
def maFonctExt():
    return(maFonctInt())

# Attention ERORR trop tôt
#maFonctExt()

def maFonctInt():
    return()

# ici on peut appeler maFonctExt car maFonctInt est définie
#maFonctExt()


# Partie 4 — Types de variables:

a = 5
print(type(a))
a = 5.5
print(type(a))
a = "toto"
print(type(a))
a = (1,2,3)
print(type(a))
a = [1,2,3]
print(type(a))


# Partie 5 — Lambda:

fn = lambda x: x**2
print(fn(2))

#ex1
score = 8
resultat = "Reçu" if score >= 10 else "Échec"
resultat2 = "Mention" if score >=16 else "Passable"
print(resultat2)

# Partie 6 — Fonctions et variables:

# ex2
def saluer():
    return "Hello !"
a = saluer
b = saluer()

print(type(a))
print(type(b))
print(a)


# Partie 7 — Vérification de type:

def soustraction(a: int, b: int):
    if (type(a)) != int:
        return("error")
    return a - b

print(soustraction(10.5, 5))
#print(type(soustraction(10.5, 5)))

estPaire = lambda x: x%2 == 0
print(estPaire(4))
print(estPaire(5))