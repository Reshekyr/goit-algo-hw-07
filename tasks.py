from __future__ import annotations
from typing import Optional
from bst import Node, BinarySearchTree


# Task 1
def find_max(root: Optional[Node]) -> Optional[int]:
    """Return the maximum value in BST/AVL, or None if tree is empty."""
    if root is None:
        return None
    cur = root
    while cur.right is not None:
        cur = cur.right
    return cur.value


# Task 2
def find_min(root: Optional[Node]) -> Optional[int]:
    """Return the minimum value in BST/AVL, or None if tree is empty."""
    if root is None:
        return None
    cur = root
    while cur.left is not None:
        cur = cur.left
    return cur.value


# Task 3
def sum_values(root: Optional[Node]) -> int:
    """Return sum of all values in BST/AVL. Empty tree -> 0."""
    if root is None:
        return 0
    return root.value + sum_values(root.left) + sum_values(root.right)


def main() -> None:
    tree = BinarySearchTree.from_values([10, 4, 20, 2, 8, 15, 30])
    print("Max:", find_max(tree.root))      # 30
    print("Min:", find_min(tree.root))      # 2
    print("Sum:", sum_values(tree.root))    # 89


if __name__ == "__main__":
    main()
