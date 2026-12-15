# ЛР10 — Структуры данных: Stack, Queue, Linked List и бенчмарки

## Краткая теория

* **Стек (Stack)** — структура данных с принципом доступа **LIFO** (*Last In, First Out* — последним пришёл, первым ушёл). Все операции производятся с вершины стека (последнего элемента `list`).
* **Очередь (Queue)** — структура данных с принципом доступа **FIFO** (*First In, First Out* — первым пришёл, первым ушёл). Элементы добавляются в конец (хвост) и забираются из начала (головы) на базе `collections.deque`.
* **Односвязный список (Singly Linked List)** — цепочка узлов `Node`, где каждый узел хранит данные (`value`) и адрес следующего узла (`next`). Узлы располагаются в памяти непоследовательно, а сам список задаётся ссылкой на первый узел (`head`).


## Задание A

### Стек

Стек работает по принципу **LIFO** (последним пришёл - первым ушёл) на базе стандартного `list`.

#### `stack_push`
Добавление элемента на вершину стека.  
**Сложность O(1) (амортизированно):**
```python
def stack_push(st: list, item) -> None:
    """Добавить элемент на вершину стека."""
    st.append(item)
```

#### `stack_pop`
Снятие и возврат верхнего элемента стека.  
**Сложность O(1):**
```python
def stack_pop(st: list):
    """Снять верхний элемент стека и вернуть его (при пустом стеке — IndexError)."""
    if not st:
        raise IndexError("Невозможно выполнить pop: стек пуст")
    return st.pop()
```

#### `stack_peek`
Просмотр верхнего элемента без его удаления.  
**Сложность O(1):**
```python
def stack_peek(st: list):
    """Вернуть верхний элемент без удаления (None, если стек пуст)."""
    if not st:
        return None
    return st[-1]
```

#### `stack_is_empty`
Проверка стека на пустоту.  
**Сложность O(1):**
```python
def stack_is_empty(st: list) -> bool:
    """Вернуть True, если стек пуст, иначе False."""
    return len(st) == 0
```

#### `is_balanced`
Проверка корректности скобочной последовательности для `()`, `[]`, `{}`.  
**Сложность O(n):**
```python
def is_balanced(s: str) -> bool:
    """Проверить правильность скобочной последовательности (), [], {}."""
    st =
    pairs = {")": "(", "]": "[", "}": "{"}
    opening = set(pairs.values())
    for ch in s:
        if ch in opening:
            stack_push(st, ch)
        elif ch in pairs:
            if stack_is_empty(st) or stack_pop(st) != pairs[ch]:
                return False
    return stack_is_empty(st)
```

### Очередь

Очередь работает по принципу **FIFO** (первым пришёл — первым ушёл) на базе `collections.deque`.

#### `queue_enqueue`
Добавление элемента в хвост очереди.  
**Сложность O(1):**
```python
def queue_enqueue(q: deque, item) -> None:
    """Добавить элемент в конец очереди."""
    q.append(item)
```

#### `queue_dequeue`
Извлечение и возврат первого элемента из головы очереди.  
**Сложность O(1):**
```python
def queue_dequeue(q: deque):
    """Взять элемент из начала очереди и вернуть его (при пустой — IndexError)."""
    if not q:
        raise IndexError("Невозможно выполнить dequeue: очередь пуста")
    return q.popleft()
```

#### `queue_peek`
Просмотр первого элемента очереди без удаления.  
**Сложность O(1):**
```python
def queue_peek(q: deque):
    """Вернуть первый элемент без удаления (None, если очередь пуста)."""
    if not q:
        return None
    return q
```

#### `queue_is_empty`
Проверка очереди на пустоту.  
**Сложность O(1):**
```python
def queue_is_empty(q: deque) -> bool:
    """Вернуть True, если очередь пуста, иначе False."""
    return len(q) == 0
```

**Пример выполнения функций (`python3 -m src.lab10.structures`):**
![](../images/lab10/img1.png)


## Задание B: односвязный список 

### Класс узла `Node`
Узел хранит значение (`value`) и ссылку на следующий узел (`next`).
```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
```

### Функции над списком

#### `ll_prepend`
Добавление элемента в начало списка.  
**Сложность O(1):**
```python
def ll_prepend(head: Node | None, value) -> Node:
    """Добавить элемент в начало. Возвращает новую голову."""
    return Node(value, next=head)
```

#### `ll_append`
Добавление элемента в конец списка.  
**Сложность O(n):**
```python
def ll_append(head: Node | None, value) -> Node:
    """Добавить элемент в конец списка. Возвращает голову."""
    new_node = Node(value)
    if head is None:
        return new_node
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new_node
    return head
```

#### `ll_from_list`
Сборка односвязного списка из обычного `list`.  
**Сложность O(n):**
```python
def ll_from_list(values: list) -> Node | None:
    """Собрать связный список из обычного list (для пустого — None)."""
    head = None
    for value in reversed(values):
        head = ll_prepend(head, value)
    return head
```

#### `ll_to_list`
Преобразование связного списка обратно в обычный `list`.  
**Сложность O(n):**
```python
def ll_to_list(head: Node | None) -> list:
    """Вернуть обычный список значений от головы к хвосту."""
    values =
    cur = head
    while cur is not None:
        values.append(cur.value)
        cur = cur.next
    return values
```

#### `ll_length`
Подсчёт количества узлов в списке.  
**Сложность O(n):**
```python
def ll_length(head: Node | None) -> int:
    """Посчитать количество узлов проходом от головы."""
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count
```

#### `ll_insert`
Вставка элемента на позицию по индексу `idx`.  
**Сложность O(1)** в лучшем случае (`idx == 0`) и **O(n)** в худшем (проход до позиции `idx - 1`).
```python
def ll_insert(head: Node | None, idx: int, value) -> Node:
    """Вставить элемент по индексу idx в диапазоне [0, len]."""
    if idx < 0:
        raise IndexError("Индекс не может быть отрицательным")
    if idx == 0:
        return ll_prepend(head, value)

    cur = head
    for _ in range(idx - 1):
        if cur is None:
            raise IndexError("Индекс выходит за пределы списка")
        cur = cur.next

    if cur is None:
        raise IndexError("Индекс выходит за пределы списка")

    cur.next = Node(value, next=cur.next)
    return head
```

#### `ll_remove`
Удаление первого вхождения узла со значением `value`.  
**Сложность O(1)** в лучшем случае (удаление головы) и **O(n)** в худшем (поиск по всему списку).
```python
def ll_remove(head: Node | None, value) -> Node | None:
    """Удалить первое вхождение значения value (иначе ValueError)."""
    if head is None:
        raise ValueError("Значение не найдено")
    if head.value == value:
        return head.next

    cur = head
    while cur.next is not None and cur.next.value != value:
        cur = cur.next
    if cur.next is None:
        raise ValueError("Значение не найдено")
    cur.next = cur.next.next
    return head
```

#### `ll_reverse`
Разворот односвязного списка на месте тремя указателями (`prev`, `cur`, `nxt`).  
**Сложность O(n):**
```python
def ll_reverse(head: Node | None) -> Node | None:
    """Развернуть список на месте тремя ссылками."""
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev
```

#### `ll_repr`
Формирование строкового представления списка.  
**Сложность O(n):** обходит все узлы и объединяет их значения в строку вида `[1] -> [2] -> [3] -> None`.
```python
def ll_repr(head: Node | None) -> str:
    """Вернуть строковое представление списка (для пустого — 'None')."""
    if head is None:
        return "None"
    parts =
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)
```

**Пример выполнения функций (`python3 -m src.lab10.linked_list`):**
![](../images/lab10/img2.png)


## Задание C

### Результат в терминале
![](../images/lab10/img3.png)
![](../images/lab10/img4.png)

### Выводы

`list.pop` медленнее `deque.popleft`, потому что pop(0) сдвигает все элементы (O(n²)), а popleft - O(1).

`list.insert` медленнее `ll_prepend`, потому что `insert(0, x)` сдвигает элементы (O(n²)), а `ll_prepend` меняет одну ссылку (O(1)).