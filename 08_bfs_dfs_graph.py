"""
08 - BFS / DFS Graph

Explication simple
------------------
Un graphe, c'est comme une carte de chemins.

Chaque point est un noeud.
Chaque lien entre deux points est une route.

DFS : Depth First Search
- on va le plus loin possible dans un chemin ;
- puis on revient.

BFS : Breadth First Search
- on visite d'abord les voisins proches ;
- puis les voisins des voisins.

Quand utiliser ce pattern ?
---------------------------
- Explorer des relations.
- Vérifier si un chemin existe.
- Parcourir une grille.
- Problèmes avec mots comme graph, grid, island, path, connected.

Résumé
------
DFS est naturel avec la récursion.
BFS utilise une queue : premier arrivé, premier traité.
"""

from collections import deque


def dfs_recursive(graph: dict[str, list[str]], node: str, visited: set[str] | None = None) -> list[str]:
    """Exemple simple : parcours DFS récursif."""
    if visited is None:
        visited = set()

    visited.add(node)
    order = [node]

    for neighbor in graph[node]:
        if neighbor not in visited:
            order.extend(dfs_recursive(graph, neighbor, visited))

    return order


def bfs(graph: dict[str, list[str]], start: str) -> list[str]:
    """Exemple simple : parcours BFS avec une queue."""
    visited = {start}
    queue = deque([start])
    order: list[str] = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


def valid_path(number_of_nodes: int, edges: list[list[int]], source: int, destination: int) -> bool:
    """
    Exemple type LeetCode : Find if Path Exists in Graph.

    On reçoit des liens, puis on construit un dictionnaire de voisins.
    """
    graph: dict[int, list[int]] = {}

    for node in range(number_of_nodes):
        graph[node] = []

    for first, second in edges:
        graph[first].append(second)
        graph[second].append(first)

    visited = {source}
    queue = deque([source])

    while queue:
        node = queue.popleft()

        if node == destination:
            return True

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return False


if __name__ == "__main__":
    graph_example = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["E"],
        "D": [],
        "E": [],
    }

    print("DFS récursif")
    print(dfs_recursive(graph_example, "A"))

    print("\nBFS")
    print(bfs(graph_example, "A"))

    print("\nPath Exists")
    print(valid_path(3, [[0, 1], [1, 2], [2, 0]], 0, 2))  # True
    print(valid_path(6, [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5))  # False


# Petit résumé :
# DFS explore un chemin en profondeur avant de revenir.
# BFS explore d'abord les voisins proches avec une queue.
