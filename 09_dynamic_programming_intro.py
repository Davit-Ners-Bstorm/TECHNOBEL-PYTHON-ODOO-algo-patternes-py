"""
09 - Dynamic Programming Intro

Explication simple
------------------
Dynamic Programming, souvent appelé DP, veut dire :
"éviter de refaire le même calcul".

Si une fonction recalcule plusieurs fois la même chose, on peut garder le résultat
dans un cache. En Python, un dictionnaire suffit très bien pour commencer.

Quand utiliser ce pattern ?
---------------------------
- On voit les mêmes sous-problèmes revenir.
- Une récursion devient très lente.
- Le problème demande souvent "combien de façons".

Résumé
------
Memoization = on garde en mémoire les résultats déjà calculés.
Ce n'est pas plus compliqué qu'un dictionnaire utilisé comme cache.
"""


def fibonacci_naive(number: int) -> int:
    """Version naïve : simple, mais elle recalcule énormément."""
    if number <= 1:
        return number

    return fibonacci_naive(number - 1) + fibonacci_naive(number - 2)


def fibonacci_memo(number: int, memo: dict[int, int] | None = None) -> int:
    """Version avec memoization : on évite les recalculs."""
    if memo is None:
        memo = {}

    if number in memo:
        return memo[number]

    if number <= 1:
        return number

    memo[number] = fibonacci_memo(number - 1, memo) + fibonacci_memo(number - 2, memo)
    return memo[number]


def climb_stairs(number_of_steps: int, memo: dict[int, int] | None = None) -> int:
    """
    Exemple type LeetCode : Climbing Stairs.

    Pour arriver à la marche n, on peut venir :
    - de la marche n - 1 avec un pas ;
    - de la marche n - 2 avec deux pas.
    """
    if memo is None:
        memo = {}

    if number_of_steps in memo:
        return memo[number_of_steps]

    if number_of_steps <= 2:
        return number_of_steps

    memo[number_of_steps] = climb_stairs(number_of_steps - 1, memo) + climb_stairs(number_of_steps - 2, memo)
    return memo[number_of_steps]


if __name__ == "__main__":
    print("Fibonacci naïf")
    print(fibonacci_naive(10))  # 55

    print("\nFibonacci avec memo")
    print(fibonacci_memo(35))  # rapide

    print("\nClimbing Stairs")
    print(climb_stairs(2))  # 2
    print(climb_stairs(3))  # 3
    print(climb_stairs(5))  # 8


# Petit résumé :
# DP sert à éviter de refaire les mêmes calculs.
# La memoization garde les résultats déjà connus dans un dictionnaire.
