def reverse_insertion_sort(A):
    for i in range(1, len(A)):
        key = A[i]
        j = i - 1

        while j >= 0 and A[j] < key:
            A[j + 1] = A[j]
            j -= 1

        A[j + 1] = key

    return A

arr = [4, 1, 5, 2, 3]

print("Unsorted Array:", arr)

sorted_arr = reverse_insertion_sort(arr)

print("Sorted in Reverse:", sorted_arr)