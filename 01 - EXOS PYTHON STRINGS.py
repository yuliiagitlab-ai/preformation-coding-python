# Exercises strings - PYTHON

"""
Exercice 1 : Longueur d'une chaîne
● Demandez à l'utilisateur d'entrer une phrase en utilisant la fonction input().
● Stockez la phrase dans une variable nommée phrase.
● Utilisez la fonction len() pour obtenir la longueur de la chaîne.
● Affichez le résultat avec print().
"""

phrase = input("Exsercice 1:\nEntrez une phrase : ")
longueur = len(phrase)
print(f"La longueur de la phrase est : {longueur}")


"""
Exercice 2 : Conversion en majuscules
● Demandez à l'utilisateur d'entrer son prénom avec input().
● Stockez ce prénom dans une variable first_name.
● Convertissez le prénom en majuscules en utilisant la méthode .upper().
● Affichez le résultat avec print().
"""

first_name = input("\nExsercice 2:\nEntrez votre prénom : ")
print(f"Votre prénom en majuscules est : {first_name.upper()}")


"""
Exercice 3 : Conversion en minuscules
● Demandez à l'utilisateur d'entrer le nom de sa ville en utilisant input().
● Stockez cette valeur dans une variable city.
● Convertissez le nom de la ville en minuscules à l'aide de la méthode .lower().
● Affichez le résultat avec print().
"""

city = input("\nExsercice 3:\nVous habitez où (tapez en majuscules): ")
print(f"Vous habitez à: {city.lower()}")


"""
Exercice 4 : Extraction d'une sous-chaîne
● Déclarez une variable sentence contenant la phrase :
"JavaScript est un langage puissant."
● Utilisez le slicing pour extraire le mot "langage".
● Affichez le mot extrait avec print().
"""

sentence = "JavaScript est un langage puissant."
mot = sentence[18:25]
print(f"\nExsercice 4:\nLe mot extrait est : {mot}")


"""
Exercice 5 : Recherche d'un mot dans une chaîne
● Déclarez une variable text contenant :
"Le développement web est passionnant."
● Vérifiez si le mot "web" est présent dans la chaîne en utilisant soit la méthode .find()
(qui retourne l'indice ou -1 si non trouvé), soit l'opérateur in pour obtenir un booléen.
● Affichez le résultat avec print().
"""

text = "Le développement web est passionnant."
position = text.find("web")
print(f"\nExsercice 5:\nLe mot 'web' commence à l'indice : {position}")

# Résultat : Si le mot est trouvé, .find() retourne l'indice de départ (ici 17). Sinon, il retourne -1.


"""
Exercice 6 : Remplacement de texte
● Déclarez une variable message contenant :
"J'aime les pommes et les bananes."
● Utilisez la méthode .replace() pour remplacer "pommes" par "fraises".
● Affichez la nouvelle phrase avec print().
"""

message = "J'aime les pommes et les bananes."
remplacer = message.replace("pommes", "fraises")
print(f"\nExsercice 6:\nLa nouvelle phrase : {remplacer}")


"""
Exercice 8 : Suppression des espaces en début et fin
● Demandez à l'utilisateur d'entrer une phrase (contenant des espaces superflus en début
et fin) en utilisant input().
● Stockez la saisie dans une variable user_input.
● Utilisez la méthode .strip() pour supprimer les espaces inutiles.
● Affichez le résultat avec print().
"""

user_input = input("\nExsercice 8:\nEntrez une phrase (avec des espaces superflus) : ")
clean_input = user_input.strip()
print(f"Phrase nettoyée : '{clean_input}'")


"""
Exercice 9 : Vérification de l'inclusion d'un mot
● Déclarez une variable quote contenant :
"La vie est belle."
● Vérifiez si le mot "belle" est présent dans la chaîne en utilisant l'opérateur in.
● Affichez le résultat (par exemple, True ou False) avec print().
"""

quote = "La vie est belle."
present = "belle" in quote
print(f"\nExsercice 9:\nLe mot 'belle' est présent dans la phrase '{quote}': {present}")

# Résultat : Le mot 'belle' est présent dans la phrase : True


"""
Exercice 10 : Concaténation de chaînes
● Demandez à l'utilisateur d'entrer deux mots avec input().
● Stockez ces valeurs dans deux variables word1 et word2.
● Concaténez les deux mots en une seule chaîne, soit avec l'opérateur +, soit à l'aide
d'une méthode de formatage.
● Affichez le résultat avec print().
"""


# Demander à l'utilisateur d'entrer deux mots
word1 = input("\nExsercice 10:\nEntrez le premier mot : ")
word2 = input("Entrez le deuxième mot : ")

# Méthode 1 : concaténation avec l'opérateur +
resultat_plus = word1 + word2
print("\nRésultat avec + :", resultat_plus)

# Méthode 2 : concaténation avec un espace (plus naturel)
resultat_espace = word1 + " " + word2
print("Résultat avec espace :", resultat_espace)

# Méthode 3 : formatage avec f-string
resultat_fstring = f"{word1} {word2}"
print("Résultat avec f-string :", resultat_fstring)

print("\nFIN\n")