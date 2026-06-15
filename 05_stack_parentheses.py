"""
05 - Stack / Parentheses

Explication simple
------------------
Une stack, c'est une pile.
Comme une pile d'assiettes :

- on ajoute au-dessus avec push ;
- on enlève au-dessus avec pop ;
- le dernier arrivé est le premier à partir.

On appelle ça LIFO : Last In, First Out.

Quand utiliser ce pattern ?
---------------------------
- Parenthèses.
- Historique.
- Annuler la dernière action.
- Garder le dernier élément ouvert.

Résumé
------
Pour les parenthèses, la dernière parenthèse ouverte doit être la première fermée.
C'est exactement le comportement d'une stack.
"""


def stack_demo() -> None:
    """Exemple simple : push et pop."""
    stack: list[str] = []

    print("Pile au départ :", stack)

    stack.append("assiette 1")
    stack.append("assiette 2")
    stack.append("assiette 3")
    print("Après append :", stack)

    last_item = stack.pop()
    print("On retire :", last_item)
    print("Pile après pop :", stack)


def is_valid_parentheses(text: str) -> bool:
    """Exemple type LeetCode : Valid Parentheses."""
    stack: list[str] = []

    # Chaque fermante attend une ouvrante précise.
    matching_opening = {
        ")": "(",
        "]": "[",
        "}": "{",
    }

    for char in text:
        if char in "([{":
            stack.append(char)
            print(f"J'ouvre {char}, stack={stack}")
        else:
            if not stack:
                return False

            last_opening = stack.pop()
            print(f"Je ferme {char}, j'avais ouvert {last_opening}")

            if last_opening != matching_opening[char]:
                return False

    # Si la stack est vide, tout a été fermé correctement.
    return len(stack) == 0


if __name__ == "__main__":
    print("Démo stack")
    stack_demo()

    print("\nValid Parentheses")
    print(is_valid_parentheses("()[]{}"))  # True
    print(is_valid_parentheses("([{}])"))  # True
    print(is_valid_parentheses("(]"))  # False


# Petit résumé :
# Une stack garde le dernier élément ajouté au-dessus.
# Pour les parenthèses, la dernière ouvrante doit être la première fermée.
