import argparse
from dataclasses import dataclass


ALGORITHMS = ("fifo", "lru", "optimal")
DEMO_PAGES = [1, 2, 3, 1, 4, 2, 1]


@dataclass(frozen=True)
class Step:
    number: int
    page: int
    hit: bool
    evicted: int | None
    memory: tuple[int, ...]


def optimal_victim(memory, future_pages):
    for page in memory:
        if page not in future_pages:
            return page
    return max(memory, key=future_pages.index)


def simulate(algorithm, capacity, pages):
    memory = []

    for index, page in enumerate(pages):
        evicted = None
        hit = page in memory
        if hit:
            if algorithm == "lru":
                memory.remove(page)
                memory.append(page)
        else:
            if len(memory) == capacity:
                if algorithm == "optimal":
                    evicted = optimal_victim(memory, pages[index + 1:])
                    memory.remove(evicted)
                else:
                    # FIFO'da ilk yüklenen, LRU'da en uzun süredir erişilmeyen sayfa.
                    evicted = memory.pop(0)
            memory.append(page)

        yield Step(index + 1, page, hit, evicted, tuple(memory))


def print_simulation(algorithm, capacity, pages):
    print(f"\n{algorithm.upper()} | {capacity} çerçeve | Dizi: {' '.join(map(str, pages))}")
    print(f"{'Adım':>4}  {'Sayfa':>5}  {'Sonuç':<6}  {'Çıkan':>5}  Bellek")

    faults = 0
    for step in simulate(algorithm, capacity, pages):
        if not step.hit:
            faults += 1
        result = "HIT" if step.hit else "FAULT"
        evicted = "-" if step.evicted is None else step.evicted
        contents = list(step.memory) + ["-"] * (capacity - len(step.memory))
        print(f"{step.number:>4}  {step.page:>5}  {result:<6}  {evicted:>5}  {contents}")
    return faults


def main():
    parser = argparse.ArgumentParser(description="Sayfa Değiştirme Simülatörü")
    parser.add_argument("--algoritma", choices=(*ALGORITHMS, "hepsi"), default="fifo",
                        help="çalıştırılacak algoritma (varsayılan: fifo)")
    parser.add_argument("--cerceve", type=int, default=3,
                        help="bellekteki çerçeve sayısı (varsayılan: 3)")
    parser.add_argument("--sayfalar", type=int, nargs="+", default=DEMO_PAGES,
                        help="boşlukla ayrılmış sayfa numaraları")
    args = parser.parse_args()

    if args.cerceve < 1:
        parser.error("çerçeve sayısı en az 1 olmalı")
    if any(page < 0 for page in args.sayfalar):
        parser.error("sayfa numaraları 0 veya pozitif olmalı")

    algorithms = ALGORITHMS if args.algoritma == "hepsi" else (args.algoritma,)
    results = {name: print_simulation(name, args.cerceve, args.sayfalar) for name in algorithms}

    print("\nÖzet")
    for name, faults in results.items():
        hits = len(args.sayfalar) - faults
        print(f"{name.upper():<7}  Sayfa hatası: {faults}  İsabet: {hits}")


if __name__ == "__main__":
    main()
