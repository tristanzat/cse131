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

def partition(list, low, high):
    # Choose the pivot halfway through the sublist
    mid = low + math.floor((high - low) / 2)
    pivot = list[mid]

    # Move the pivot out of the way, to the front of the sublist
    list[low], list[mid] = list[mid], list[low]

    # Pointers start at the ends of the remaining elements
    left = low + 1
    right = high

    while True:
        # Start left search: look for an element greater than the pivot
        while left <= right and list[left] <= pivot:
            left = left + 1

        # Start right search: look for an element less than the pivot
        while left <= right and list[right] >= pivot:
            right = right - 1

        # Pointers stopped on two separate elements
        if left < right:
            list[left], list[right] = list[right], list[left]
            left = left + 1
            right = right - 1
        # End condition --- pointers met or crossed
        else:
            break

    # list[right] is now the last element belonging on the pivot's left side
    # Pivot is compared to that element; if out of sorted order, swap them
    if right > low:
        list[low], list[right] = list[right], list[low]

    # Pivot is now in its known position
    return right

def quick_sort(list, low, high):
    # A one-element sublist is made into a known position
    if low >= high:
        return

    pivot_idx = partition(list, low, high)

    # Sublists form on either side of the known pivot position
    quick_sort(list, low, pivot_idx - 1)
    quick_sort(list, pivot_idx + 1, high)

def sort(list):
    # Only the one array is used: never copied, never resized
    if len(list) > 1:
        quick_sort(list, 0, len(list) - 1)

def main(list = None):
    if list is None:
        list = [random.randint(0, 99) for _ in range(20)]
    print(f"unsorted: {list}")
    sort(list)
    print(f"  sorted: {list}")
    return list

main()
