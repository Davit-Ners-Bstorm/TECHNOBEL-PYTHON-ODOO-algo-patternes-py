"""
04 - Hashmap Counting

Explication simple
------------------
En Python, une hashmap est souvent un dictionnaire.

Un dictionnaire permet de retrouver une information très vite avec une clé.
Pour compter, c'est parfait :

- clé = élément ;
- valeur = nombre de fois où on l'a vu.

Quand utiliser ce pattern ?
---------------------------
- Compter des lettres, mots, nombres.
- Vérifier si deux choses ont les mêmes fréquences.
- Retrouver rapidement si un élément existe déjà.

Résumé
------
Un dictionnaire évite souvent une boucle dans une boucle.
On gagne en clarté et en efficacité.
"""


def count_letters(word: str) -> dict[str, int]:
    """Exemple simple : compter les lettres d'un mot."""
    counts: dict[str, int] = {}

    for letter in word:
        if letter not in counts:
            counts[letter] = 0

        counts[letter] += 1

    return counts


def is_valid_anagram(first: str, second: str) -> bool:
    """Exemple type LeetCode : Valid Anagram."""
    if len(first) != len(second):
        return False

    return count_letters(first) == count_letters(second)


def two_sum(numbers: list[int], target: int) -> list[int]:
    """
    Autre exemple type LeetCode : Two Sum.

    Pour chaque nombre, on cherche son complément.
    Si target vaut 9 et number vaut 2, le complément est 7.
    """
    seen: dict[int, int] = {}

    for index, number in enumerate(numbers):
        complement = target - number

        if complement in seen:
            return [seen[complement], index]

        # On garde le nombre actuel pour les prochains tours.
        seen[number] = index

    return []


if __name__ == "__main__":
    print("Compter les lettres")
    print(count_letters("banana"))

    print("\nValid Anagram")
    print(is_valid_anagram("listen", "silent"))  # True
    print(is_valid_anagram("hello", "world"))  # False

    print("\nTwo Sum")
    print(two_sum([2, 7, 11, 15], 9))  # [0, 1]


# Petit résumé :
# Un dictionnaire est parfait pour compter ou retrouver vite une valeur.
# Souvent, il remplace une boucle dans une boucle par une seule boucle claire.
