# Algo Patterns / LeetCode training

Ce dossier est un mini support de cours pour une journée d'entraînement aux patterns d'algorithmique.

L'idée n'est pas de devenir une machine à LeetCode en une journée. L'idée est plus simple : apprendre à reconnaître les formes classiques des problèmes, puis choisir une stratégie correcte au lieu de partir dans tous les sens.

## C'est quoi un pattern algo ?

Un pattern algo, c'est une méthode qui revient souvent.

Par exemple :

- si une liste est triée, on peut souvent éviter de tout parcourir ;
- si on doit compter des éléments, un dictionnaire aide beaucoup ;
- si on explore des chemins, on pense souvent à DFS ou BFS.

Un pattern, c'est donc une sorte de réflexe. On voit un problème, on repère des indices, puis on choisit un outil.

## Pourquoi LeetCode n'est pas juste "être fort en Python" ?

Python aide à écrire du code clair, mais LeetCode teste surtout la logique.

On peut connaître les listes, les dictionnaires et les fonctions, mais rester bloqué parce qu'on ne sait pas encore :

- quelle information garder en mémoire ;
- quand avancer dans une liste ;
- quand recommencer, annuler un choix ou explorer une autre piste ;
- comment éviter de refaire dix fois le même calcul.

Le but de ce dossier est de construire ces réflexes petit à petit.

## Tableau des patterns

| Pattern | Quand l'utiliser | Exemple type |
| --- | --- | --- |
| Binary search | Liste triée, recherche rapide, position d'insertion | Search Insert Position |
| Two pointers | Liste triée, palindrome, paire avec une somme donnée | Two Sum II, Valid Palindrome |
| Sliding window | Sous-tableau ou sous-chaîne consécutive | Maximum Average Subarray |
| Hashmap counting | Compter, retrouver vite, vérifier des fréquences | Valid Anagram, Two Sum |
| Stack | Parenthèses, historique, dernier élément à traiter en premier | Valid Parentheses |
| Recursion | Problème qui se répète en plus petit | Factorial, parcours d'arbre |
| Backtracking | Essayer des choix, explorer, revenir en arrière | Subsets, Generate Parentheses |
| DFS / BFS | Explorer un graphe, une grille, des chemins | Path Exists, Number of Islands |
| Dynamic programming | Recalculs répétitifs, sous-problèmes identiques | Fibonacci, Climbing Stairs |
| Sorting | Trier pour simplifier la logique | Contains Duplicate, Merge Intervals |

## Ordre conseillé pour la journée

1. `10_sorting_basics.py` pour rappeler pourquoi l'ordre des données change tout.
2. `01_binary_search.py` pour exploiter une liste déjà triée.
3. `02_two_pointers.py` pour apprendre à bouger deux index intelligemment.
4. `03_sliding_window.py` pour travailler sur des morceaux consécutifs.
5. `04_hashmap_counting.py` pour compter et retrouver vite.
6. `05_stack_parentheses.py` pour voir une pile simple.
7. `06_recursion_basics.py` pour comprendre cas de base et appel récursif.
8. `07_backtracking.py` pour apprendre le trio choisir / explorer / annuler.
9. `08_bfs_dfs_graph.py` pour explorer des chemins.
10. `09_dynamic_programming_intro.py` pour éviter de refaire le même calcul.

## Mini plan de cours sur une journée

Matin :

- 09h00 - 09h30 : intro aux patterns et lecture du tableau.
- 09h30 - 10h15 : sorting + binary search.
- 10h15 - 11h15 : two pointers.
- 11h15 - 12h15 : sliding window.

Après-midi :

- 13h15 - 14h15 : hashmap counting.
- 14h15 - 15h00 : stack.
- 15h00 - 16h00 : recursion + backtracking.
- 16h00 - 17h00 : DFS/BFS + intro DP.
- 17h00 - 17h30 : mini quiz, refaire un exercice sans regarder, discussion.

## Comment choisir le bon pattern ?

Quelques indices utiles :

- liste triée -> binary search / two pointers ;
- besoin de compter -> hashmap ;
- parenthèses / historique / retour arrière immédiat -> stack ;
- sous-tableau consécutif -> sliding window ;
- explorer des chemins -> DFS/BFS ;
- essayer plusieurs choix et revenir en arrière -> backtracking ;
- recalculs répétitifs -> dynamic programming.

Attention : un problème peut mélanger plusieurs patterns. Au début, ce n'est pas grave. On s'entraîne déjà à reconnaître le premier bon indice.

## Comment réviser

- Relire le pattern avec un exemple simple.
- Refaire l'exemple simple sans regarder la solution.
- Refaire l'exemple type LeetCode.
- Changer les valeurs des tests.
- Expliquer l'algo à quelqu'un avec des mots simples.

Si vous arrivez à expliquer pourquoi vous bougez `left`, pourquoi vous utilisez un dictionnaire, ou pourquoi vous faites `pop()`, vous avez vraiment compris.
