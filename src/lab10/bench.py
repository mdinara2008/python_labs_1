import timeit
from collections import deque
from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend

def bench_queue(n: int):
    """n раз list.pop(0) против n раз deque.popleft()."""
    lst = list(range(n))
    dq = deque(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_dq = timeit.timeit(lambda: dq.popleft(), number=n)
    return t_list, t_dq

def bench_prepend(n: int) -> tuple[float, float]:
    """Сравнение n вставок в начало: list.insert(0, x) против head = ll_prepend(head, x)."""
    lst = []
    t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)

    def run_ll():
        head = None
        for _ in range(n):
            head = ll_prepend(head, 1)

    t_ll = timeit.timeit(run_ll, number=1)
    return t_list, t_ll

def main():
    rows = []
    print(f"{'Операция':<18} | {'n':<8} | {'list (с)':<10} | {'deque/ll (с)':<13} | {'Во сколько раз':<15}")
    print("-" * 75)

    for n in (10_000, 100_000):
        t_list_q, t_dq = bench_queue(n)
        ratio_q = t_list_q / t_dq if t_dq > 0 else 0
        print(f"{'queue pop(0)':<18} | {n:<8} | {t_list_q:<10.5f} | {t_dq:<13.5f} | {f"{ratio_q:.1f}x":<14}")
        rows.append({"operation": "queue", "n": n, "list_sec": f"{t_list_q:.6f}", "fast_sec": f"{t_dq:.6f}", "ratio": f"{ratio_q:.1f}"})

        t_list_p, t_ll = bench_prepend(n)
        ratio_p = t_list_p / t_ll if t_ll > 0 else 0
        print(f"{'prepend':<18} | {n:<8} | {t_list_p:<10.5f} | {t_ll:<13.5f} | {f"{ratio_q:.1f}x":<14}")
        rows.append({"operation": "prepend", "n": n, "list_sec": f"{t_list_p:.6f}", "fast_sec": f"{t_ll:.6f}", "ratio": f"{ratio_p:.1f}"})

    write_csv(rows, "data/lab10/bench.csv", header=["operation", "n", "list_sec", "fast_sec", "ratio"])

if __name__ == "__main__":
    main()



