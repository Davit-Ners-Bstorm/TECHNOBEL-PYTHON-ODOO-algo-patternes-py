"""
07 - Backtracking

Explication simple
------------------
Le backtracking, c'est essayer un choix, explorer ce qu'il donne,
puis revenir en arrière pour essayer autre chose.

Image simple : un labyrinthe.
Tu avances dans un couloir. Si ça bloque, tu reviens au dernier croisement.

Le trio à retenir :

- append = je choisis ;
- appel récursif = j'explore ;
- pop = j'annule mon choix.

Quand utiliser ce pattern ?
---------------------------
- Générer toutes les possibilités.
- Essayer plusieurs choix.
- Revenir en arrière proprement.
- Exemples : permutations, subsets, generate parentheses.

Résumé
------
Le backtracking peut sembler magique, mais il suit toujours le même rythme :
choisir, explorer, annuler.

Note : un Sudoku solver utilise exactement ce pattern, mais avec plus de règles.
"""


def generate_permutations(items: list[str]) -> list[list[str]]:
    """Exemple simple : générer toutes les permutations de ["A", "B", "C"]."""
    results: list[list[str]] = []
    current: list[str] = []
    used: set[str] = set()

    def backtrack(depth: int = 0) -> None:
        indent = "  " * depth

        if len(current) == len(items):
            print(f"{indent}solution trouvée : {current}")
            results.append(current.copy())
            return

        for item in items:
            if item in used:
                continue

            print(f"{indent}je choisis {item}")
            current.append(item)
            used.add(item)

            backtrack(depth + 1)

            removed = current.pop()
            used.remove(item)
            print(f"{indent}j'annule {removed}")

    backtrack()
    return results


def subsets(numbers: list[int]) -> list[list[int]]:
    """Exemple type LeetCode : Subsets."""
    results: list[list[int]] = []
    current: list[int] = []

    def backtrack(start_index: int) -> None:
        # À chaque étape, current est un subset valide.
        results.append(current.copy())

        for index in range(start_index, len(numbers)):
            current.append(numbers[index])
            backtrack(index + 1)
            current.pop()

    backtrack(0)
    return results


if __name__ == "__main__":
    print("Permutations avec trace")
    print(generate_permutations(["A", "B", "C"]))

    print("\nSubsets")
    print(subsets([1, 2, 3]))


# Petit résumé :
# Backtracking = je choisis, j'explore, j'annule.
# On l'utilise quand on doit tester plusieurs possibilités proprement.
