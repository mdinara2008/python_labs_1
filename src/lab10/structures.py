from collections import deque
from typing import Any

def stack_push(st, item) -> None:
    st.append(item)

def stack_pop(st) -> Any:
    if not st:
        raise IndexError("Пустой стек")
    return st.pop()

def stack_peek(st) -> Any | None:
    return st[-1] if st else None

def stack_is_empty(st) -> bool:
    return len(st) == 0


def queue_enqueue(q, item) -> None:
    q.append(item)

def queue_dequeue(q) -> Any:
    if not q:
        raise IndexError("Пустая очередь")
    return q.popleft()

def queue_peek(q) -> Any | None:
    return q[0] if q else None

def queue_is_empty(q) -> bool:
    return len(q) == 0


def is_balanced(s: str) -> bool:
    st = []
    pairs = {")": "(", "]": "[", "}": "{"}
    opening = set(pairs.values())

    for ch in s:
        if ch in opening:
            stack_push(st, ch)
        elif ch in pairs:
            if stack_is_empty(st) or stack_pop(st) != pairs[ch]:
                return False

    return stack_is_empty(st)


def main():
    st = []
    print("Пустой стек:", st, "пуст?", stack_is_empty(st))
    stack_push(st, 5)
    stack_push(st, 10)
    stack_push(st, 15)
    print("Стек после push:", st)
    print("Верхний элемент:", stack_peek(st))
    print("Удалили:", stack_pop(st), "осталось:", st)

    q = deque()
    print("Очередь пуста?", queue_is_empty(q))
    queue_enqueue(q, 5)
    queue_enqueue(q, 10)
    queue_enqueue(q, 15)
    print("Очередь после enqueue:", list(q))
    print("Первый элемент:", queue_peek(q))
    print("Удалили:", queue_dequeue(q), "осталось:", list(q))

    print("Скобки ([]{}):", is_balanced("([]{})"))
    print("Скобки ([)]:", is_balanced("([)]"))
    print("Скобки ((:", is_balanced("(("))


if __name__ == "__main__":
    main()
