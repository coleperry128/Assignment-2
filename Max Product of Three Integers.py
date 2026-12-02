# Max Product of Three Integers

def findmaxproductof3(A):
    # First take the list and sort it with insertion sort
    for i in range(1, len(A)):          # Start with the 2nd element (index 1) because we compare it with the first element
        n = A[i] # This is the value of the current (ith) element that we will swap with the left elements left of it (if out of order)
        j = i - 1
        
        while j >= 0 and n < A[j]:      # Comparing the n element with the one to its left and making sure its not a negative index (which would mean the last element of the list)
            A[j+1] = A[j]               # Do the swap
            j = j - 1                   # Move on to the next element to the left
        A[j+1] = n                      # Finally move the ith element to the position where it's in order compared to whats left of it

    # The maximum product of any 3 integers in the list has be of the 3 largest integers in the list, so we multiply the last three in the sorted list
    maxproduct = A[-1] * A[-2] * A[-3]  # Find product of last 3 integers
    return maxproduct
