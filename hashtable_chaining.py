
from typing import Any, List, Tuple, Optional, Hashable, Iterable
import random

class HashTableChaining:
    """Hash table with separate chaining and dynamic resizing."""
    def __init__(self, capacity: int = 8, load_factor_max: float = 0.75):
        self._m = max(4, capacity)
        self._n = 0
        self._buckets: List[List[Tuple[Hashable, Any]]] = [[] for _ in range(self._m)]
        self._alpha_max = load_factor_max
        # universal hashing-ish parameters
        self._p = 2**61 - 1
        self._a = random.randrange(1, self._p-1)
        self._b = random.randrange(0, self._p-1)

    def _hash(self, key: Hashable) -> int:
        h = hash(key) & ((1<<61)-1)
        return ((self._a * h + self._b) % self._p) % self._m

    def _resize(self, new_m: int) -> None:
        items = list(self.items())
        self._m = max(4, new_m)
        self._buckets = [[] for _ in range(self._m)]
        self._n = 0
        self._a = random.randrange(1, self._p-1)
        self._b = random.randrange(0, self._p-1)
        for k, v in items:
            self.insert(k, v)

    def insert(self, key: Hashable, value: Any) -> None:
        if self._n + 1 > self._alpha_max * self._m:
            self._resize(self._m * 2)
        idx = self._hash(key)
        bucket = self._buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._n += 1

    def search(self, key: Hashable) -> Optional[Any]:
        idx = self._hash(key)
        for k, v in self._buckets[idx]:
            if k == key:
                return v
        return None

    def delete(self, key: Hashable) -> bool:
        idx = self._hash(key)
        bucket = self._buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._n -= 1
                if self._m > 8 and self._n < self._m * 0.25:
                    self._resize(self._m // 2)
                return True
        return False

    def __len__(self) -> int:
        return self._n

    def items(self) -> Iterable[Tuple[Hashable, Any]]:
        for b in self._buckets:
            for it in b:
                yield it
