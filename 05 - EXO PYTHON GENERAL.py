# Exercises - PYTHON

"""
1. Types de données
Contexte : Vous concevez un outil simple pour recueillir des informations de base sur un
nouveau livre dans la base de données d’une librairie.

Exercice :
1. Créez les variables suivantes :
○ book_title (chaîne de caractères)
○ number_of_pages (entier)
○ price (flottant)
○ stock (entier)
2. En fonction de stock, créez une variable flottante potential_income:
○ Si stock est supérieur à 0, définissez combien sera le potential_income.
○ Sinon si stock est 0, définissez potential_income en tant que 0.
○ Si stock est négatif, definissez potential_income en tant que False
3. Affichez la valeur de chaque variable et utilisez également type() pour afficher le type
de chaque variable.

Objectif :
● Manipuler différents types de données et appliquer une simple condition.
"""


print("\nExercice 1:\n")

book_title = "Mur de Grek"
number_of_pages = 250
price = 8.57
stock = 10

# Condition pour définir potential_income
if stock > 0:
    potential_income = price * stock
elif stock == 0:
    potential_income = 0
else:
    potential_income = False

# Afficher les valeurs
print("book_title:", book_title, type(book_title))
print("number_of_pages:", number_of_pages, type(number_of_pages))
print("price:", price, type(price))
print("stock:", stock, type(stock))
print("potential_income:", potential_income, type(potential_income))



"""
2. Chaînes de caractères
Contexte : Vous créez un court message promotionnel pour une librairie.

Exercice :
1. Demandez à l’utilisateur son nom et stockez-le dans customer_name.
2. Demandez son livre préféré et stockez-le dans fav_book.
3. Si la longueur de fav_book (len(fav_book)) est supérieure à 10, 
affichez « Wow, c’est un titre très long ! », 
sinon affichez « Ce titre est plutôt concis ! ».
4. Puis, créez un message promotionnel, par exemple :
"Bonjour <nom de l’utilisateur>, ne manquez pas notre promotion sur <son livre favori> !"
5. Affichez le message, sa longueur (len(message)), puis le message en majuscules et
en minuscules.

Objectif :
● Pratiquer la saisie utilisateur, la manipulation de chaînes (concatenation, longueur) et
une condition simple basée sur la longueur d’une chaîne.
"""


print("\nExercice 2:\n")

customer_name = input("Saisez votre nom: ")
fav_book = input("Saisez votre livre préféré: ")

# Vérifier la longueur du titre
if len(fav_book) > 10:
    print("\nWow, c’est un titre très long !")
else:
    print("\nCe titre est plutôt concis !")

# Créer le message promotionnel
message = f"Bonjour {customer_name}, ne manquez pas notre promotion sur '{fav_book}' !"

# Afficher le message
print(message)

# Afficher la longueur du message
print("Longueur du message:", len(message))

# Afficher en majuscules
print(message.upper())

# Afficher en minuscules
print(message.lower())


"""
3. Booléens
Contexte : Votre librairie propose une vente spéciale uniquement si le magasin est ouvert et
qu’il y a suffisamment de stock.

Exercice :
1. Créez deux variables booléennes :
○ store_open (par exemple True)
○ enough_inventory (par exemple False)
2. Si store_open et enough_inventory sont toutes deux True, 
affichez « Nous pouvons lancer la promotion ! ».
3. Sinon, si store_open est True mais enough_inventory est False, 
affichez « Commandez plus de stock avant de lancer la promotion. ».
4. Sinon, affichez « Le magasin est fermé. Aucune promotion aujourd’hui. ».

Objectif :
● Utiliser des valeurs booléennes avec des instructions conditionnelles pour gérer
plusieurs scénarios logiques.
"""


print("\nExercice 3:\n")

store_open = True
enough_inventory = False

if store_open and enough_inventory:
    print("Nous pouvons lancer la promotion !")
elif store_open and not(enough_inventory):
    print("Commandez plus de stock avant de lancer la promotion.")
else:
    print("Le magasin est fermé. Aucune promotion aujourd’hui.")



"""
4. Truthy/Falsy
Contexte : Vous disposez de données saisies par les utilisateurs qui peuvent parfois être vides
ou nulles.

Exercice :
1. Créez la liste suivante :
user_inputs = ["", "John", 0, 42, None, "Book", []]
2. Créez deux listes vides : truthy_values = [] et falsy_values = [].
3. Parcourez chaque élément de user_inputs :
○ Si l’élément est truthy, ajoutez-le à truthy_values.
○ Sinon, ajoutez-le à falsy_values.
4. Si len(truthy_values) est supérieur à 3, affichez « Nous avons beaucoup de
valeurs valides ! », sinon affichez « Certaines données sont peut-être manquantes ou vides. ».
5. Affichez truthy_values et falsy_values.

Objectif :
● Comprendre la classification truthy/falsy en Python, organiser les valeurs en deux
catégories et ajouter une condition pour vérifier la taille d’une liste.
"""


print("\nExercice 4:\n")

user_inputs = ["", "John", 0, 42, None, "Book", []]

truthy_values = []
falsy_values = []

for value in user_inputs:
    if value:
        truthy_values.append(value)
    else:falsy_values.append(value)

# Vérifier la taille de truthy_values
if len(truthy_values) > 3:
    print("Nous avons beaucoup de valeurs valides !")
else:
    print("Certaines données sont peut-être manquantes ou vides.")

# Afficher les listes
print("Truthy values:", truthy_values)
print("Falsy values:", falsy_values)



"""
5. Listes
Contexte : Vous voulez suivre les cinq meilleures ventes de livres de la semaine, puis prendre
une décision en fonction de la taille de la liste.

Exercice :
1. Initialisez une liste vide : best_sellers = [].
2. Demandez cinq fois à l’utilisateur de saisir un titre de livre, en ajoutant chaque titre à
best_sellers. (utilisez une boucle)
3. Affichez la liste complète des meilleures ventes.
4. Triez la liste par ordre alphabétique en utilisant .sort().
5. Supprimez le dernier élément de la liste triée (en simulant un livre en rupture de stock) 
et affichez la liste mise à jour.
6. Si la liste mise à jour contient moins de 3 éléments, 
affichez « Nous avons besoin de plus de best-sellers en stock ! », 
sinon affichez « Ces best-sellers sont encore disponibles. ».

Objectif :
● Pratiquer la création de listes, l’ajout d’éléments, le tri et la suppression d’un élément,
ainsi que l’utilisation d’une condition basée sur la longueur de la liste.
"""


print("\nExercice 5:\n")

best_sellers = []

# Demander 5 titres de livres
for i in range(5):
    livre = input("Saisissez un titre de livre: ")
    best_sellers.append(livre)

# Afficher la liste complète
print("\nListe des best-sellers:", best_sellers)

# Trier la liste par ordre alphabétique
best_sellers.sort()
print("Liste triée:", best_sellers)

# best_sellers.sort(key=str.lower)
# Python tient compte de la casse (majuscules et minuscules) lors du tri
# Dans l'ordre ASCII : A B C ... Z puis a b c ... z

# Supprimer le dernier élément
best_sellers.pop()
print("Liste mise à jour:", best_sellers)

# Vérifier la longueur de la liste
if len(best_sellers) < 3:
    print("Nous avons besoin de plus de best-sellers en stock !")
else:
    print("Ces best-sellers sont encore disponibles.")



"""
6. Tuples
Contexte : Votre magasin propose trois niveaux de fidélité, chacun ayant un taux de réduction fixe.

Exercice :
1. Créez un tuple membership_discounts contenant trois taux de réduction, par
exemple (0.05, 0.10, 0.15).
2. Affichez l’intégralité du tuple.
3. Affichez le premier et le dernier taux de réduction en utilisant leur index.
4. Essayez de modifier le premier taux de réduction (par exemple,
membership_discounts[0] = 0.08) et observez l’erreur qui se produit.
5. Utilisez une condition pour vérifier si l’un des taux de réduction est >= 0.15. Si oui,
affichez « Nous proposons un taux de réduction spécial haut de gamme ! ».

Objectif :
● Comprendre l’immutabilité (on ne peut pas changer) des tuples et employer une
condition pour détecter un certain niveau de réduction.
"""


print("\nExercice 6:\n")

membership_discounts = (0.05, 0.10, 0.15)

print(f"Tuple: {membership_discounts}")

print(f"le premier et le dernier éléments: {membership_discounts[0], membership_discounts[-1]}")

# membership_discounts[0] = 0.08  # provoque une erreur

for reduct in membership_discounts:
    if reduct >= 0.15:
        print("Nous proposons un taux de réduction spécial haut de gamme !")


"""
7. Ensembles (Sets)
Contexte : Vous souhaitez déterminer les genres littéraires uniques disponibles dans votre
librairie.

Exercice :
- Créez une liste de genres avec des doublons, par exemple :
genres = ["Fantasy", "Romance", "Fantasy", "Mystery", "Romance"]
1. Convertissez cette liste en un set unique_genres.
2. Affichez la liste d’origine et le nouvel ensemble.
3. Ajoutez « Sci-Fi » au set et affichez-le à nouveau.
4. Si « Drama » ne se trouve pas dans unique_genres, affichez « Nous devrions
peut-être ajouter Drama à notre collection. ».

Objectif :
● Découvrir comment les ensembles éliminent les doublons et apprendre à vérifier
l’appartenance (in / not in).
"""


print("\nExercice 7:\n")

genres = ["Fantasy", "Romance", "Fantasy", "Mystery", "Romance"]

# 1. Convertir la liste en set
unique_genres = set(genres)

# 2. Afficher la liste et le set
print("Liste originale:", genres)
print("Ensemble unique:", unique_genres)

# 3. Ajouter "Sci-Fi"
unique_genres.add("Sci-Fi")
print("Après ajout:", unique_genres)

# 4. Vérifier si "Drama" est dans le set
if "Drama" not in unique_genres:
    print("Nous devrions peut-être ajouter Drama à notre collection.")


"""
8. Dictionnaires
Contexte : Vous devez stocker des informations de base sur un client de la librairie.

Exercice :
1. Créez un dictionnaire vide customer_profile.
2. Demandez à l’utilisateur son nom, son âge et son genre littéraire préféré.
3. Stockez ces valeurs dans customer_profile sous les clés "name", "age" et
"favorite_genre".
4. Affichez le dictionnaire entier.
5. Si l’âge du client est inférieur à 18, affichez « Proposer uniquement des
recommandations de littérature jeunesse. », sinon affichez « Proposer toutes les
recommandations, y compris la littérature adulte. ».

Objectif :
● Pratiquer la création et la mise à jour de dictionnaires, récupérer des valeurs par clé et
utiliser une condition pour adapter une recommandation.
"""


print("\nExercice 8:\n")

# 1. créer un dictionnaire vide
customer_profile = {}

# 2. demander les informations
name = input("Entrez votre nom: ")
age = int(input("Entrez votre âge: "))
favorite_genre = input("Quel est votre genre littéraire préféré? ")

# 3. stocker les valeurs dans le dictionnaire
customer_profile["name"] = name
customer_profile["age"] = age
customer_profile["favorite_genre"] = favorite_genre

# 4. afficher le dictionnaire
print("Profil client:", customer_profile)

# 5. condition selon l'âge
if customer_profile["age"] < 18:
    print("Proposer uniquement des recommandations de littérature jeunesse.")
else:
    print("Proposer toutes les recommandations, y compris la littérature adulte.")



"""
9. Conditions
Contexte : Vous devez calculer les frais de livraison pour une commande en ligne en fonction
du montant total de la commande.

Exercice :
1. Demandez à l’utilisateur le montant total de sa commande (float) et stockez-le dans
order_total.
2. Si order_total est supérieur ou égal à 50, définissez shipping_cost = 0.
3. Sinon, si order_total est entre 25 et 49.99, définissez shipping_cost = 5.
4. Sinon, définissez shipping_cost = 10.
5. Affichez « Vos frais de livraison s’élèvent à : <frais de livraison> ».
6. Si shipping_cost est égal à 0, affichez également « Vous bénéficiez de la livraison
gratuite ! ».

Objectif :
● Mettre en pratique les instructions if/elif/else dans un scénario concret de facturation des
frais de livraison.
"""


print("\nExercice 9:\n")

# 1. demander le montant de la commande
order_total = float(input("Entrez le montant total de votre commande: "))

# 2,3,4. conditions pour les frais de livraison
if order_total >= 50:
    shipping_cost = 0
elif order_total >= 25:
    shipping_cost = 5
else:
    shipping_cost = 10

# 5. afficher les frais
print(f"Vos frais de livraison s'élèvent à : {shipping_cost}")

# 6. vérifier si la livraison est gratuite
if shipping_cost == 0:
    print("Vous bénéficiez de la livraison gratuite !")


"""
10. Boucles While
Contexte : Vous souhaitez simuler un mini-processus de passage en caisse, recueillant tous
les articles jusqu’à ce que l’utilisateur ait terminé.

Exercice :
1. Initialisez une liste vide cart.
2. Utilisez une boucle while True pour demander à l’utilisateur le nom d’un article
(input("Saisissez un article (ou 'fini' pour terminer) : ")).
3. Si l’utilisateur tape « fini », utilisez break pour sortir de la boucle.
4. Sinon, ajoutez l’article à cart.
5. Après la boucle, affichez « Votre panier : », suivi de chaque article de la liste.
6. Si len(cart) est égal à 0, affichez « Votre panier est vide. Ajoutez des articles avant
de passer en caisse ! », sinon affichez « Passer à la caisse ? ».

Objectif :
● Utiliser une boucle while avec une condition de sortie (break) et ajouter une
vérification finale via une instruction conditionnelle.
"""


print("\nExercice 10:\n")

cart = []

while True:
    article = input("Saisissez un article (ou 'fini' pour terminer) : ")

    if article == "fini":
        break
    else:
        cart.append(article)
    
print("Votre panier :")

for item in cart:
    print(item)

if len(cart) == 0:
    print("Votre panier est vide. Ajoutez des articles avant de passer en caisse !")
else:
    print("Passer à la caisse ?")



"""
11. Boucles For
Contexte : Vous avez une liste de vos employés et vous souhaitez leur envoyer un message de
bienvenue ou des consignes selon leur rôle.

Exercice :
Créez une liste de tuples, où chaque tuple contient le nom et le rôle d’un employé, par exemple
employees = [("Alice", "cashier"), ("Bob", "manager"), ("Charlie", "stocker")]
1. Utilisez une boucle for pour parcourir employees.
2. Pour chaque (name, role) :
○ Affichez un message de bienvenue : « Bonjour, <name> ! ».
○ Si role est "manager", affichez « N’oubliez pas de gérer les rapports du jour. ».
○ Sinon, affichez « Bonne journée de travail ! ».

Objectif :
● Parcourir une liste de tuples avec une boucle for et utiliser une instruction
conditionnelle pour adapter le message selon le rôle.
"""


print("\nExercice 11:\n")

employees = [("Alice", "cashier"), ("Bob", "manager"), ("Charlie", "stocker")]

for name, role in employees:

    print(f"Bonjour, {name} !")

    if role == "manager":
        print("N’oubliez pas de gérer les rapports du jour.")
    else:
        print("Bonne journée de travail !")


"""
12. Fonctions
Contexte : Vous avez besoin d’une fonction pour vérifier si le prix d’un livre rentre dans le
budget d’un client.

Exercice :
1. Définissez une fonction is_affordable(price, budget) qui retourne True si
price <= budget, et False sinon.
2. À l’intérieur de la fonction, ajoutez également une condition :
○ Si price ou budget sont négatifs, affichez « Prix ou budget invalide ! » et
retournez False.
3. Appelez cette fonction plusieurs fois avec différentes valeurs de price et budget, puis
affichez les résultats.
4. Si le résultat est True, affichez « Vous pouvez acheter ce livre ! », sinon affichez « Ce
livre dépasse votre budget. ».

Objectif :
● Pratiquer la définition de fonction, les paramètres, les valeurs de retour et les
conditionnels.
"""


print("\nExercice 12:\n")

def is_affordable(price, budget):

    if price < 0 or budget < 0:
        print("Prix ou budget invalide !")
        return False

    if price <= budget:    # return price <= budget
        return True
    else:
        return False

tests = [(10, 20), (25, 20), (-5, 10)]

for price, budget in tests:

    result = is_affordable(price, budget)

    if result:
        print("Vous pouvez acheter ce livre !")
    else:
        print("Ce livre dépasse votre budget.")

# On peut raccourcir la fonction, car l'expression: price <= budget
# retourne déjà True ou False.
"""
def is_affordable(price, budget):

    if price < 0 or budget < 0:
        print("Prix ou budget invalide !")
        return False

    return price <= budget
"""


"""
13. Fonctions

1. Créez une fonction calculate_average(notes) qui prend en paramètre une liste de
notes (flottants ou entiers).
2. La fonction doit retourner la moyenne de ces notes.
3. Si la liste est vide, la fonction doit afficher un message d’erreur (« Liste vide ! ») et
renvoyer None.
4. Testez la fonction avec :
○ Une liste de plusieurs notes (e.g., [12, 15.5, 18, 9])
○ Une liste vide ([])
Objectif :
● Manipuler une liste à l’intérieur d’une fonction.
● Gérer un cas particulier (liste vide).
● Retourner un résultat approprié (moyenne ou None).
"""


print("\nExercice 13:\n")

def calculate_average(notes):

    if len(notes) == 0:
        print("Liste vide !")
        return None

    total = sum(notes)
    average = total / len(notes)

    return average


# Test 1
notes1 = [12, 15.5, 18, 9]
result1 = calculate_average(notes1)
print("Moyenne :", result1)

# Test 2
notes2 = []
result2 = calculate_average(notes2)
print("Moyenne :", result2)


"""
14. Fonctions

Créez une fonction word_lengths(words) qui prend en paramètre une liste de mots
(chaînes de caractères).
La fonction doit construire et retourner un dictionnaire où chaque clé est un mot, et la valeur
associée est la longueur de ce mot.
Si la liste est vide, retournez un dictionnaire vide.
Testez la fonction en lui passant plusieurs listes différentes :
● Par exemple ["Bonjour", "Python", "Programmation"]
● Ou encore une liste vide [].
"""


print("\nExercice 14:\n")

def word_lengths(words):

    if len(words) == 0:
        return {}

    result = {}

    for word in words:
        result[word] = len(word)

    return result


# Test 1
words1 = ["Bonjour", "Python", "Programmation"]
print(word_lengths(words1))

# Test 2
words2 = []
print(word_lengths(words2))

print("\nFIN\n")