
import random
from typing import List

def quicksort_random(a: List[int]) -> None:
    """In-place randomized quicksort using iterative stack."""
    if not a:
        return
    def partition(arr, low, high):
        p = random.randint(low, high)
        arr[p], arr[high] = arr[high], arr[p]
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i+1], arr[high] = arr[high], arr[i+1]
        return i+1
    stack = [(0, len(a)-1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            q = partition(a, low, high)
            if q-1-low > high-(q+1):
                stack.append((low, q-1)); stack.append((q+1, high))
            else:
                stack.append((q+1, high)); stack.append((low, q-1))

def quicksort_deterministic(a: List[int]) -> None:
    """In-place deterministic quicksort using first element as pivot."""
    if not a:
        return
    def partition(arr, low, high):
        arr[low], arr[high] = arr[high], arr[low]
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i+1], arr[high] = arr[high], arr[i+1]
        return i+1
    stack = [(0, len(a)-1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            q = partition(a, low, high)
            if q-1-low > high-(q+1):
                stack.append((low, q-1)); stack.append((q+1, high))
            else:
                stack.append((q+1, high)); stack.append((low, q-1))
