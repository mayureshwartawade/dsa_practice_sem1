"""
Data Structure Practice: Reverse a Singly Linked List
Reverses nodes in-place by re-pointing `next` references.
"""


class Node:
    def __init__(self, val: int, next: "Node | None" = None) -> None:
        self.val = val
        self.next = next


def reverse_list(head: Node | None) -> Node | None:
    prev: Node | None = None
    curr = head

    while curr is not None:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    return prev


def from_list(values: list[int]) -> Node | None:
    head: Node | None = None
    for val in reversed(values):
        head = Node(val, head)
    return head


def to_list(head: Node | None) -> list[int]:
    out: list[int] = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    for case in ([1, 2, 3, 4, 5], [1, 2], [7], []):
        rev = reverse_list(from_list(case))
        print(f"{case} -> {to_list(rev)}")
