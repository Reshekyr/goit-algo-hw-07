from __future__ import annotations
from dataclasses import dataclass, field
from typing import List


@dataclass
class Comment:
    text: str
    author: str = ""
    replies: List["Comment"] = field(default_factory=list)
    is_deleted: bool = False

    def add_reply(self, reply: "Comment") -> None:
        self.replies.append(reply)

    def remove_reply(self) -> None:
        # “видаляємо” сам коментар (як у прикладі)
        self.text = "Цей коментар було видалено."
        self.author = ""
        self.is_deleted = True

    def display(self, indent: int = 0) -> None:
        prefix = " " * (indent * 4)
        if self.is_deleted:
            print(f"{prefix}{self.text}")
        else:
            print(f"{prefix}{self.author}: {self.text}")

        for r in self.replies:
            r.display(indent + 1)


if __name__ == "__main__":
    root_comment = Comment("Яка чудова книга!", "Бодя")
    reply1 = Comment("Книга повне розчарування :(", "Андрій")
    reply2 = Comment("Що в ній чудового?", "Марина")

    root_comment.add_reply(reply1)
    root_comment.add_reply(reply2)

    reply1_1 = Comment("Не книжка, а перевели купу паперу ні нащо...", "Сергій")
    reply1.add_reply(reply1_1)

    reply1.remove_reply()

    root_comment.display()
