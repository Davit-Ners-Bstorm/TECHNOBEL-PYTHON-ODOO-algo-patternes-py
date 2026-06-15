"""
01 - Binary Search

Explication simple
------------------
La recherche binaire sert à trouver une valeur dans une liste triée.

Recherche linéaire :
- on regarde élément par élément ;
- si la liste est grande, ça peut prendre longtemps.

Binary search :
- on regarde le milieu ;
- si la valeur cherchée est plus petite, on garde la moitié gauche ;
- si elle est plus grande, on garde la moitié droite.

On coupe donc le problème en deux à chaque étape.

Quand utiliser ce pattern ?
---------------------------
- La liste est triée.
- On cherche une valeur.
- On cherche une position où insérer une valeur.

Résumé
------
`left` et `right` délimitent la zone où la réponse peut encore être.
`mid` est le milieu de cette zone.
À chaque tour, on élimine une moitié.
"""


def linear_search(numbers: list[int], target: int) -> int:
    """Exemple simple de recherche classique, élément par élément."""
    for index, number in enumerate(numbers):
        if number == target:
            return index

    return -1


def binary_search(numbers: list[int], target: int) -> int:
    """Trouver l'index de target dans une liste triée, ou -1 si absent."""
    left = 0
    right = len(numbers) - 1

    # Tant que la zone de recherche existe encore.
    while left <= right:
        # On prend le milieu entre left et right.
        mid = (left + right) // 2
        value = numbers[mid]

        print(f"left={left}, right={right}, mid={mid}, value={value}")

        if value == target:
            return mid

        if value < target:
            # Trop petit : la réponse ne peut être qu'à droite.
            left = mid + 1
        else:
            # Trop grand : la réponse ne peut être qu'à gauche.
            right = mid - 1

    return -1


def search_insert_position(numbers: list[int], target: int) -> int:
    """
    Exemple type LeetCode : Search Insert Position.

    On veut trouver l'index de target.
    Si target n'est pas dans la liste, on retourne l'index où il devrait être inséré.
    """
    left = 0
    right = len(numbers) - 1

    while left <= right:
        mid = (left + right) // 2

        if numbers[mid] == target:
            return mid

        if numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    # Quand la boucle s'arrête, left est la position d'insertion.
    return left


if __name__ == "__main__":
    sorted_numbers = [2, 4, 7, 10, 15, 20, 28]

    print("Recherche linéaire :", linear_search(sorted_numbers, 15))
    print("Binary search avec trace :")
    print("Résultat :", binary_search(sorted_numbers, 15))

    print("\nSearch Insert Position")
    print(search_insert_position([1, 3, 5, 6], 5))  # 2
    print(search_insert_position([1, 3, 5, 6], 2))  # 1
    print(search_insert_position([1, 3, 5, 6], 7))  # 4


# Petit résumé :
# Binary search fonctionne seulement si les données sont triées.
# À chaque tour, on garde la moitié qui peut encore contenir la réponse.
