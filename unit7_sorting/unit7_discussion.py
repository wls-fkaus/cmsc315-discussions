"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # sort customer oreer numbers using bubble sort
    sorted_list = lst.copy()

    # compare neighbor order numbers
    for i in range(len(sorted_list)):
        for j in range(len(sorted_list) - i - 1):
            #swap orders if out of order
            if sorted_list[j] > sorted_list[j + 1]:
                sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]
    return sorted_list


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # a list with one or zero elements is already sorted
    if len(lst) <= 1:
        return lst

    #divide the order list into two halves
    middle = len(lst) // 2
    left_half = lst[:middle]
    right_half = lst[middle:]

    #sort both halves
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    return merge(left_sorted, right_sorted)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    #combine two sorted groups of customer orders
    result = []
    i = 0
    j = 0

    #compare order numbers and add the smaller one
    while i < len(left) and j < len(right):
        if left[i] <= right [j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    #add any remaining orders
    while i < len(left):
        result.append(left[i])
        i+= 1
    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    order1 = [1045, 1012, 1089, 1003, 1027, 1064, 1018, 1005]

    print("Original Order Numbers:", order1)

    print("Bubble Sort:", bubble_sort(order1))
    print("Merge Sort:", merge_sort(order1))

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    order2 = [2099, 2019, 2083, 2039, 2098, 2093, 2039, 2016, 2009]

    print("Orignal Order Numbers:", order2)

    bubble_result = bubble_sort(order2)
    merge_result = merge_sort(order2)

    print("Bubble Sort:", bubble_result)
    print("Merge Sort:", merge_result)

    # compare
    if bubble_result == merge_result:
        print("Comparison: Both algorithms sorted the orders correctly.")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    #no orders
    empty_orders = []
    print("\nNo Customer Orders:", empty_orders)
    print("Bubble Sort:", bubble_sort(empty_orders))
    print("Merge Sort:", merge_sort(empty_orders))

    #Duplicate order numbers
    duplicate_orders = [1004, 1002, 1004, 1005, 1007, 1007, 1009]
    print("\nOrders with Duplicate Numbers:", duplicate_orders)
    print("Bubble Sort:", bubble_sort(duplicate_orders))
    print("Merge Sort:", merge_sort(duplicate_orders))




if __name__ == "__main__":
    main()