"""08-read-lists
Permet de lire des données depuis un fichier CSV et de
manipuler des listes numériques.
"""

from typing import List

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename: str) -> List[List[int]]:
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        List[List[int]]: le contenu du fichier (1 list par ligne)
    """
    data: List[List[int]] = []
    with open(filename, mode="r", encoding="utf8") as file:
        for line in file.readlines():
            # Supprime les espaces et sauts de ligne, puis convertit en int
            numbers = [int(x) for x in line.strip().split(";")]
            data.append(numbers)
    return data

def get_list_k(data: List[List[int]], k: int) -> List[int]:
    """Retourne la k-ième liste de la liste de listes.

    Args:
        data (List[List[int]]): Liste de listes.
        k (int): Indice de la liste à retourner.

    Returns:
        List[int]: La k-ième liste.
    """
    return data[k]

def get_first(lst: List[int]) -> int:
    """Retourne le premier élément d'une liste.

    Args:
        lst (List[int]): La liste à traiter.

    Returns:
        int: Premier élément de la liste.
    """
    return lst[0]

def get_last(lst: List[int]) -> int:
    """Retourne le dernier élément d'une liste.

    Args:
        lst (List[int]): La liste à traiter.

    Returns:
        int: Dernier élément de la liste.
    """
    return lst[-1]


def get_max(lst: List[int]) -> int:
    """Retourne la valeur maximale d'une liste.

    Args:
        lst (List[int]): La liste à traiter.

    Returns:
        int: Valeur maximale.
    """
    return max(lst)

def get_min(lst: List[int]) -> int:
    """Retourne la valeur minimale d'une liste.

    Args:
        lst (List[int]): La liste à traiter.

    Returns:
        int: Valeur minimale.
    """
    return min(lst)

def get_sum(lst: List[int]) -> int:
    """Retourne la somme des éléments d'une liste.

    Args:
        lst (List[int]): La liste à traiter.

    Returns:
        int: Somme des éléments.
    """
    return sum(lst)


#### Fonction principale


def main() -> None:
    """Fonction principale"""
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    print(k, get_list_k(data, 37))

if __name__ == "__main__":
    main()
