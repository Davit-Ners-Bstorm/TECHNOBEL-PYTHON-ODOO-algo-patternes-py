"""
02 - Two Pointers

Explication simple
------------------
Two pointers veut dire "deux pointeurs".
Imagine deux doigts posés sur une liste :

- un doigt à gauche ;
- un doigt à droite.

On les déplace selon ce qu'on voit.

Quand utiliser ce pattern ?
---------------------------
- Liste triée.
- Chercher deux valeurs qui vont ensemble.
- Vérifier un palindrome.
- Éviter une double boucle quand on peut avancer intelligemment.

Résumé
------
Si la somme est trop petite, on avance `left`.
Si la somme est trop grande, on recule `right`.
Dans une liste triée, ce mouvement a du sens.
"""


def has_pair_with_sum(numbers: list[int], target: int) -> bool:
    """Exemple simple : existe-t-il deux nombres dont la somme vaut target ?"""
    left = 0
    right = len(numbers) - 1

    while left < right:
        current_sum = numbers[left] + numbers[right]
        print(f"left={left} ({numbers[left]}), right={right} ({numbers[right]}), sum={current_sum}")

        if current_sum == target:
            return True

        if current_sum < target:
            # Somme trop petite : on a besoin d'un nombre plus grand.
            left += 1
        else:
            # Somme trop grande : on a besoin d'un nombre plus petit.
            right -= 1

    return False


def two_sum_ii(numbers: list[int], target: int) -> list[int]:
    """
    Exemple type LeetCode : Two Sum II.

    La liste est triée.
    LeetCode demande souvent des index qui commencent à 1.
    """
    left = 0
    right = len(numbers) - 1

    while left < right:
        current_sum = numbers[left] + numbers[right]

        if current_sum == target:
            return [left + 1, right + 1]

        if current_sum < target:
            left += 1
        else:
            right -= 1

    return []


def is_valid_palindrome(text: str) -> bool:
    """Autre exemple classique : vérifier si un texte est un palindrome."""
    left = 0
    right = len(text) - 1

    while left < right:
        if text[left] != text[right]:
            return False

        left += 1
        right -= 1

    return True


if __name__ == "__main__":
    numbers = [1, 2, 4, 6, 8, 11]

    print("Existe une paire pour 10 ?")
    print(has_pair_with_sum(numbers, 10))

    print("\nTwo Sum II")
    print(two_sum_ii([2, 7, 11, 15], 9))  # [1, 2]

    print("\nPalindrome")
    print(is_valid_palindrome("radar"))  # True
    print(is_valid_palindrome("python"))  # False


# Petit résumé :
# Two pointers évite souvent une double boucle.
# Dans une liste triée, on bouge `left` ou `right` selon ce qu'on cherche.
