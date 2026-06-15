"""
06 - Recursion Basics

Explication simple
------------------
La récursion, c'est une fonction qui s'appelle elle-même.

Ça peut faire peur au début, mais il faut regarder deux choses :

1. Le cas de base : quand est-ce qu'on s'arrête ?
2. L'appel récursif : comment on avance vers ce cas de base ?

Quand utiliser ce pattern ?
---------------------------
- Un problème se répète en version plus petite.
- On parcourt une structure qui contient des sous-structures.
- On prépare le terrain pour DFS, backtracking et dynamic programming.

Résumé
------
Sans cas de base, la récursion ne s'arrête jamais.
À chaque appel, on doit se rapprocher du cas de base.
"""


def countdown(number: int) -> None:
    """Exemple simple : compter à rebours."""
    if number == 0:
        print("Go !")
        return

    print(number)
    countdown(number - 1)


def factorial(number: int) -> int:
    """Exemple classique : factorial(5) = 5 * 4 * 3 * 2 * 1."""
    if number <= 1:
        return 1

    return number * factorial(number - 1)


def factorial_with_trace(number: int, depth: int = 0) -> int:
    """Même factorial, mais avec une trace indentée pour voir les appels."""
    indent = "  " * depth
    print(f"{indent}factorial({number})")

    if number <= 1:
        print(f"{indent}cas de base -> 1")
        return 1

    result = number * factorial_with_trace(number - 1, depth + 1)
    print(f"{indent}retour factorial({number}) -> {result}")
    return result

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


if __name__ == "__main__":
    print("Countdown")
    countdown(3)

    print("\nFactorial simple")
    print(factorial(5))  # 120

    print("\nFactorial avec trace")
    print(factorial_with_trace(4))


# Petit résumé :
# Une fonction récursive doit avoir un cas de base.
# Chaque appel doit rapprocher le problème de ce cas de base.
