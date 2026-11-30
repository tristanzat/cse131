# 1. Name:
#      Tristan Zatylny
# 2. Assignment Name:
#      Lab 13 : Segregation Sort Program
# 3. Assignment Description:
#      This program sorts an array of items using the quick sort algorithm.
# 4. What was the hardest part? Be as specific as possible.
#      The hardest part was getting the pseudocode correct in the previous assignments.
#      The actual implementation of this was very easy because I had pseudocode that would
#      work with a few minor syntax changes.
# 5. How long did it take for you to complete the assignment?
#      1 hour

import math, random

def partition(array, low, high):
    assert isinstance(array, list)
    assert 0 <= low < high, f"Error: low bound is invalid | 0 <= {low} < {high}"
    assert low < high < len(array), f"Error: high bound is invalid | {low} < {high} < {len(array)}"

    # Choose the pivot halfway through the subarray
    mid = low + math.floor((high - low) / 2)
    pivot = array[mid]

    # Move the pivot out of the way, to the front of the subarray
    array[low], array[mid] = array[mid], array[low]

    # Pointers start at the ends of the remaining elements
    left = low + 1
    right = high

    while True:
        # Start left search: look for an element greater than the pivot
        while left <= right and array[left] <= pivot:
            left = left + 1

        # Start right search: look for an element less than the pivot
        while left <= right and array[right] >= pivot:
            right = right - 1

        # Pointers stopped on two separate elements
        if left < right:
            array[left], array[right] = array[right], array[left]
            left = left + 1
            right = right - 1
        # End condition --- pointers met or crossed
        else:
            break

    # array[right] is now the last element belonging on the pivot's left side
    # Pivot is compared to that element; if out of sorted order, swap them
    if right > low:
        array[low], array[right] = array[right], array[low]

    # Pivot is now in its known position
    return right

def quick_sort(array, low, high):
    # A one-element subarray is made into a known position
    if low >= high:
        return

    assert isinstance(array, list)
    assert 0 <= low < high, f"Error: low bound is invalid | 0 <= {low} < {high}"
    assert low < high < len(array), f"Error: high bound is invalid | {low} < {high} < {len(array)}"

    pivot_idx = partition(array, low, high)

    # Subarrays form on either side of the known pivot position
    quick_sort(array, low, pivot_idx - 1)
    quick_sort(array, pivot_idx + 1, high)

def sort(array):
    assert isinstance(array, list)

    # Only the one array is used: never copied, never resized
    if len(array) > 1:
        quick_sort(array, 0, len(array) - 1)

def main(array = None):
    assert isinstance(array, list | None)

    if array is None:
        array = [random.randint(0, 99) for _ in range(20)]
    print(f"unsorted: {array}")
    sort(array)
    print(f"  sorted: {array}")
    return array

main()
