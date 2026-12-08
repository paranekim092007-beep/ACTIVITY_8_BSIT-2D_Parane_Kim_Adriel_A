def parent(i): return (i - 1) // 2
def left_child(i): return 2 * i + 1
def right_child(i): return 2 * i + 2


class MinHeap:
    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def is_empty(self):
        return len(self.heap) == 0

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from empty heap")
        return self.heap[0]

    def insert(self, value):
        self.heap.append(value)
        self._bubble_up(len(self.heap) - 1)

    def extract(self):
        if self.is_empty():
            raise IndexError("Extract from empty heap")
        min_val = self.heap[0]
        last_val = self.heap.pop()
        if not self.is_empty():
            self.heap[0] = last_val
            self._bubble_down(0)
        return min_val

    def _bubble_up(self, i):
        while i > 0 and self.heap[i] < self.heap[parent(i)]:
            self.heap[i], self.heap[parent(i)] = self.heap[parent(i)], self.heap[i]
            i = parent(i)

    def _bubble_down(self, i):
        smallest = i
        left = left_child(i)
        right = right_child(i)

        if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
            smallest = left
        if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != i:
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            self._bubble_down(smallest)

   
    def extract_all(self):
        result = []
        while not self.is_empty():
            result.append(self.extract())
        return result


class MaxHeap:
    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def is_empty(self):
        return len(self.heap) == 0

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from empty heap")
        return self.heap[0]

    def insert(self, value):
        self.heap.append(value)
        self._bubble_up(len(self.heap) - 1)

    def extract(self):
        if self.is_empty():
            raise IndexError("Extract from empty heap")
        max_val = self.heap[0]
        last_val = self.heap.pop()
        if not self.is_empty():
            self.heap[0] = last_val
            self._bubble_down(0)
        return max_val

    def _bubble_up(self, i):
        while i > 0 and self.heap[i] > self.heap[parent(i)]:
            self.heap[i], self.heap[parent(i)] = self.heap[parent(i)], self.heap[i]
            i = parent(i)

    def _bubble_down(self, i):
        largest = i
        left = left_child(i)
        right = right_child(i)

        if left < len(self.heap) and self.heap[left] > self.heap[largest]:
            largest = left
        if right < len(self.heap) and self.heap[right] > self.heap[largest]:
            largest = right

        if largest != i:
            self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
            self._bubble_down(largest)

    def extract_all(self):
        result = []
        while not self.is_empty():
            result.append(self.extract())
        return result


def heap_sort(arr):
    heap = MaxHeap()
    for val in arr:
        heap.insert(val)
   
    sorted_arr = []
    while not heap.is_empty():
        sorted_arr.insert(0, heap.extract())
    return sorted_arr


def kth_largest(nums, k):
   
    heap = MinHeap()
    for num in nums:
        heap.insert(num)
        if heap.size() > k:
            heap.extract()
    return heap.peek()


def merge_k_sorted(arrays):
    heap = MinHeap()
    result = []
    pointers = [0] * len(arrays) 

    
    for i, arr in enumerate(arrays):
        if arr:
            heap.insert((arr[0], i))

    while not heap.is_empty():
        val, arr_idx = heap.extract()
        result.append(val)
        pointers[arr_idx] += 1
        if pointers[arr_idx] < len(arrays[arr_idx]):
            next_val = arrays[arr_idx][pointers[arr_idx]]
            heap.insert((next_val, arr_idx))

    return result


class Job:
    def __init__(self, name, priority):
        self.name = name
        self.priority = priority

    def __lt__(self, other):
        return self.priority > other.priority

def priority_scheduler(jobs):
    heap = MaxHeap()
    for name, priority in jobs:
        heap.insert((-priority, name))

    order = []
    while not heap.is_empty():
        neg_prio, name = heap.extract()
        order.append(name)
    return order


if __name__ == "__main__":
    print("=" * 60)
    print("ACTIVITY 1 — Min-Heap")
    print("=" * 60)
    min_heap = MinHeap()
    input_data = [5, 9, 11, 14, 19, 17, 18, 13]
    for v in input_data:
        min_heap.insert(v)
    result = min_heap.extract_all()
    expected = [5, 9, 11, 13, 14, 17, 18, 19]
    print(f"Input:    {input_data}")
    print(f"Extracted: {result}")
    print(f"Expected: {expected}")
    print(f"✅ PASS" if result == expected else f"❌ FAIL")

    print("\n--- Edge Cases ---")
    h = MinHeap()
    print(f"Empty heap size: {h.size()}, is_empty: {h.is_empty()}")
    h.insert(42)
    print(f"Single element — peek: {h.peek()}, extract: {h.extract()}")
    h2 = MinHeap()
    for v in [3, 1, 4, 1, 5, 9, 1, 3]:
        h2.insert(v)
    print(f"Duplicates — extracted: {h2.extract_all()}")

    print("\n" + "=" * 60)
    print("ACTIVITY 2 — Max-Heap")
    print("=" * 60)
    max_heap = MaxHeap()
    for v in input_data:
        max_heap.insert(v)
    result = max_heap.extract_all()
    expected = [19, 18, 17, 14, 13, 11, 9, 5]
    print(f"Input:    {input_data}")
    print(f"Extracted: {result}")
    print(f"Expected: {expected}")
    print(f"✅ PASS" if result == expected else f"❌ FAIL")

    print("\n" + "=" * 60)
    print("ACTIVITY 3 — Heap Sort")
    print("=" * 60)
    test_cases = [
        [4, 10, 3, 5, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, 1, 4, 1, 5, 9, 3, 1],
        []
    ]
    for i, case in enumerate(test_cases, 1):
        result = heap_sort(case)
        expected = sorted(case)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"Test {i}: {case} → {result} {status}")

    print("\n" + "=" * 60)
    print("ACTIVITY 4 — Kth Largest")
    print("=" * 60)
    nums = [3, 2, 1, 5, 6, 4]
    k = 2
    result = kth_largest(nums, k)
    expected = sorted(nums, reverse=True)[k-1]
    print(f"Numbers: {nums}, k={k} → {result} (expected {expected})")
    print(f"✅ PASS" if result == expected else f"❌ FAIL")

    print(f"Duplicates [3,3,3], k=2 → {kth_largest([3,3,3], 2)} (expected 3)")
    print(f"Single [5], k=1 → {kth_largest([5], 1)} (expected 5)")

    print("\n" + "=" * 60)
    print("ACTIVITY 5 — Merge K Sorted Arrays")
    print("=" * 60)
    arrays = [[1, 4, 7], [2, 5, 8, 11], [3, 6, 9, 10, 12]]
    result = merge_k_sorted(arrays)
    expected = sorted([1, 4, 7, 2, 5, 8, 11, 3, 6, 9, 10, 12])
    print(f"Arrays: {arrays}")
    print(f"Merged: {result}")
    print(f"✅ PASS" if result == expected else f"❌ FAIL")

    print("\n" + "=" * 60)
    print("ACTIVITY 6 — Priority Scheduler")
    print("=" * 60)
    jobs = [("JobA", 3), ("JobB", 1), ("JobC", 5), ("JobD", 2)]
    order = priority_scheduler(jobs)
    expected_order = ["JobC", "JobA", "JobD", "JobB"]
    print(f"Jobs: {jobs}")
    print(f"Execution order: {order}")
    print(f"Expected:        {expected_order}")
    print(f"✅ PASS" if order == expected_order else f"❌ FAIL")

    print("\n" + "✅ All activities completed!")
