import random
import time
from collections import OrderedDict


# ---------------- LRU Cache Class ---------------- #
class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


# --------------- Functions without cache --------------- #
def range_sum_no_cache(array, left, right):
    return sum(array[left:right+1])


def update_no_cache(array, index, value):
    array[index] = value


# ----------------- Functions with cache ---------------- #
cache = LRUCache(capacity=1000)


def range_sum_with_cache(array, left, right):
    key = (left, right)
    result = cache.get(key)
    if result != -1:
        return result

    result = sum(array[left:right+1])
    cache.put(key, result)
    return result


def update_with_cache(array, index, value):
    array[index] = value

    # invalidate affected cache entries
    keys_to_remove = []
    for (l, r) in list(cache.cache.keys()):
        if l <= index <= r:
            keys_to_remove.append((l, r))
    for key in keys_to_remove:
        del cache.cache[key]


# -------------- Query generator from assignment -------------- #
def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [(random.randint(0, n // 2), random.randint(n // 2, n - 1))
           for _ in range(hot_pool)]
    queries = []

    for _ in range(q):
        if random.random() < p_update:        # ~3% update
            idx = random.randint(0, n - 1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:
            if random.random() < p_hot:       # 95% hot ranges
                left, right = random.choice(hot)
            else:                             # 5% random
                left = random.randint(0, n - 1)
                right = random.randint(left, n - 1)
            queries.append(("Range", left, right))
    return queries


# --------------------- Test Run ---------------------- #
def test_lru():
    n = 100_000
    q = 50_000
    array1 = [random.randint(1, 100) for _ in range(n)]
    array2 = list(array1)
    queries = make_queries(n, q)

    # --- Run without cache --- #
    start = time.time()
    for query in queries:
        if query[0] == "Range":
            range_sum_no_cache(array1, query[1], query[2])
        else:
            update_no_cache(array1, query[1], query[2])
    no_cache_time = time.time() - start

    # --- Run with cache --- #
    start = time.time()
    for query in queries:
        if query[0] == "Range":
            range_sum_with_cache(array2, query[1], query[2])
        else:
            update_with_cache(array2, query[1], query[2])
    cache_time = time.time() - start

    print(f"\nБез кешу : {no_cache_time:7.2f} c")
    print(f"LRU-кеш  : {cache_time:7.2f} c  (прискорення ×{no_cache_time/cache_time:.2f})\n")


if __name__ == "__main__":
    test_lru()