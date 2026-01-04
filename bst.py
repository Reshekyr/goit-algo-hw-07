from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Iterable


@dataclass
class Node:
    value: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None


class BinarySearchTree:
    def __init__(self) -> None:
        self.root: Optional[Node] = None

    def insert(self, value: int) -> None:
        if self.root is None:
            self.root = Node(value)
            return

        cur = self.root
        while True:
            if value < cur.value:
                if cur.left is None:
                    cur.left = Node(value)
                    return
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = Node(value)
                    return
                cur = cur.right

    @classmethod
    def from_values(cls, values: Iterable[int]) -> "BinarySearchTree":
        t = cls()
        for v in values:
            t.insert(v)
        return t
