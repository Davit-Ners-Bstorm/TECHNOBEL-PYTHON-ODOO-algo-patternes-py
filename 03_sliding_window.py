"""
03 - Sliding Window

Explication simple
------------------
Une sliding window, c'est une fenêtre qui glisse sur une liste ou une chaîne.

Au lieu de recalculer tout un morceau à chaque fois, on garde une fenêtre :
- on enlève ce qui sort à gauche ;
- on ajoute ce qui entre à droite.

Quand utiliser ce pattern ?
---------------------------
- On travaille sur des éléments consécutifs.
- On cherche une somme, moyenne, longueur ou condition dans un sous-tableau.
- Les mots "subarray" ou "substring" apparaissent souvent.

Résumé
------
Fenêtre fixe : taille connue, par exemple 3 nombres.
Fenêtre variable : la taille grandit ou rétrécit selon une condition.
"""


from typing import List


def max_sum_of_three(numbers: list[int]) -> int:
    """Exemple simple : trouver la plus grande somme de 3 nombres consécutifs."""
    if len(numbers) < 3:
        return 0

    window_sum = sum(numbers[0:3])
    best_sum = window_sum

    print(f"Départ : fenêtre={numbers[0:3]}, somme={window_sum}")

    for right in range(3, len(numbers)):
        left = right - 3

        # Le nombre à gauche sort de la fenêtre.
        window_sum -= numbers[left]

        # Le nouveau nombre à droite entre dans la fenêtre.
        window_sum += numbers[right]

        current_window = numbers[left + 1 : right + 1]
        print(f"Fenêtre={current_window}, somme={window_sum}")

        if window_sum > best_sum:
            best_sum = window_sum

    return best_sum


def find_max_average(numbers: list[int], k: int) -> float:
    """Exemple type LeetCode : Maximum Average Subarray I."""
    if k <= 0 or len(numbers) < k:
        return 0.0

    window_sum = sum(numbers[:k])
    best_sum = window_sum

    for right in range(k, len(numbers)):
        left = right - k
        window_sum -= numbers[left]
        window_sum += numbers[right]
        best_sum = max(best_sum, window_sum)

    return best_sum / k


def longest_substring_without_repeating(text: str) -> int:
    """
    Exemple avec fenêtre variable.

    On agrandit la fenêtre tant que les lettres ne se répètent pas.
    Si une lettre se répète, on avance `left` jusqu'à enlever le doublon.
    """
    seen: set[str] = set()
    left = 0
    best_length = 0

    for right, char in enumerate(text):
        while char in seen:
            seen.remove(text[left])
            left += 1

        seen.add(char)
        current_length = right - left + 1
        best_length = max(best_length, current_length)

    return best_length

class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        current_sum = 0
        max_sum = 0
        count = {}
        left = 0

        for right in range(len(nums)):
            current_sum += nums[right]
            count[nums[right]] = count.get(nums[right], 0) + 1

            if right - left + 1 > k:
                current_sum -= nums[left]
                count[nums[left]] -= 1

                if count[nums[left]] == 0:
                    del count[nums[left]]

                left +=1
            if right - left + 1 > k and len(count) == k:
                max_sum = max(max_sum, current_sum)
            
            
        return max_sum
        


if __name__ == "__main__":
    print("Somme max de 3 nombres consécutifs")
    print(max_sum_of_three([2, 1, 5, 1, 3, 2]))  # 9

    print("\nMaximum Average Subarray I")
    print(find_max_average([1, 12, -5, -6, 50, 3], 4))  # 12.75

    print("\nFenêtre variable")
    print(longest_substring_without_repeating("abcabcbb"))  # 3


# Petit résumé :
# Sliding window est utile quand on travaille sur des éléments consécutifs.
# On garde une fenêtre et on la fait glisser au lieu de tout recalculer.
