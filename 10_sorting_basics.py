"""
10 - Sorting Basics

Explication simple
------------------
Trier, c'est mettre les éléments dans un ordre.

Pourquoi ça aide ?
Parce qu'une fois les données triées, beaucoup de décisions deviennent simples :

- les doublons sont côte à côte ;
- les intervalles peuvent être fusionnés dans l'ordre ;
- on peut utiliser binary search ou two pointers.

Quand utiliser ce pattern ?
---------------------------
- On veut repérer des doublons.
- On veut comparer des éléments proches.
- On veut simplifier une liste d'intervalles.
- L'ordre original n'est pas important.

Résumé
------
`sorted(liste)` retourne une nouvelle liste triée.
`liste.sort()` trie la liste en place.
Trier coûte du temps, mais simplifie souvent beaucoup la suite.
"""


def sorting_demo() -> None:
    """Exemple simple : sorted() et sort()."""
    scores = [12, 8, 19, 14, 8]

    sorted_scores = sorted(scores)
    print("Liste originale :", scores)
    print("Nouvelle liste triée :", sorted_scores)

    scores.sort()
    print("Même liste triée en place :", scores)


def contains_duplicate(numbers: list[int]) -> bool:
    """Exemple type LeetCode accessible : Contains Duplicate."""
    sorted_numbers = sorted(numbers)

    for index in range(1, len(sorted_numbers)):
        if sorted_numbers[index] == sorted_numbers[index - 1]:
            return True

    return False


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """
    Exemple type LeetCode : Merge Intervals.

    On trie les intervalles par début.
    Ensuite, on compare chaque intervalle avec le dernier intervalle gardé.
    """
    if not intervals:
        return []

    sorted_intervals = sorted(intervals)
    merged = [sorted_intervals[0]]

    for current_start, current_end in sorted_intervals[1:]:
        last_interval = merged[-1]
        last_end = last_interval[1]

        if current_start <= last_end:
            # Les deux intervalles se touchent ou se chevauchent.
            last_interval[1] = max(last_end, current_end)
        else:
            merged.append([current_start, current_end])

    return merged


if __name__ == "__main__":
    print("Démo tri")
    sorting_demo()

    print("\nContains Duplicate")
    print(contains_duplicate([1, 2, 3, 1]))  # True
    print(contains_duplicate([1, 2, 3, 4]))  # False

    print("\nMerge Intervals")
    print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))


# Petit résumé :
# Trier peut rendre un problème beaucoup plus simple.
# Une fois triées, les données permettent souvent binary search ou two pointers.
