from typing import Any, Iterable

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def ll_from_list(values) -> Node | None:
    head = None
    for val in reversed(list(values)):
        head = ll_prepend(head, val)
    return head

def ll_to_list(head) -> list:
    result = []
    cur = head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result

def ll_length(head) -> int:
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count

def ll_prepend(head, value) -> Node:
    return Node(value, next=head)

def ll_append(head, value) -> Node:
    new_node = Node(value)
    if head is None:
        return new_node
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new_node
    return head

def ll_insert(head, idx: int, value) -> Node:
    if idx < 0:
        raise IndexError(f"Индекс не может быть отрицательным: {idx}")
    if idx == 0:
        return ll_prepend(head, value)

    cur = head
    for _ in range(idx - 1):
        if cur is None:
            raise IndexError(f"Индекс {idx} вне диапазона")
        cur = cur.next

    if cur is None:
        raise IndexError(f"Индекс {idx} вне диапазона")

    cur.next = Node(value, next=cur.next)
    return head

def ll_remove(head, value) -> Node | None:
    if head is None:
        raise ValueError(f"Значение {value} не найдено")
    if head.value == value:
        return head.next

    cur = head
    while cur.next is not None:
        if cur.next.value == value:
            cur.next = cur.next.next
            return head
        cur = cur.next

    raise ValueError(f"Значение {value} не найдено")

def ll_reverse(head) -> Node | None:
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev

def ll_repr(head) -> str:
    if head is None:
        return "None"
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)

def main():
    head = ll_from_list([10, 20, 30])
    print("Список из list:", ll_repr(head))
    print("Длина:", ll_length(head))

    head = ll_prepend(head, 5)
    print("После prepend(5):", ll_repr(head))

    head = ll_append(head, 40)
    print("После append(40):", ll_repr(head))

    head = ll_insert(head, 2, 99)
    print("После insert(2, 99):", ll_repr(head))

    head = ll_remove(head, 99)
    print("После remove(99):", ll_repr(head))

    print("До reverse:   ", ll_repr(head))
    head = ll_reverse(head)
    print("После reverse:", ll_repr(head))


if __name__ == "__main__":
    main()
