# Finding Absolute Distinct Values

def countabsdistinct(A):
    if len(A) == 1:   # First return 1 in the case of one element in the list as this case does not work with the following algorithm
        return 1
    
    # First we convert every element of A into its absolute value:
    for i in range(0, len(A)):
        A[i] = abs(A[i])

    # Then we sort this newly unsorted algorithm using insertion sort
    for i in range(1, len(A)):          # Start with the 2nd element (index 1) because we compare it with the first element
        n = A[i] # This is the value of the current (ith) element that we will swap with the left elements left of it (if out of order)
        j = i - 1
        
        while j >= 0 and n < A[j]:      # Comparing the n element with the one to its left and making sure its not a negative index (which would mean the last element of the list)
            A[j+1] = A[j]               # Do the swap 
            j = j - 1                   # Move on to the next element to the left
        A[j+1] = n                      # Finally move the ith element to the position where it's in order compared to whats left of it

    # Next we look for distinct values by checking if either of the adjacent elements in the list are equal.
    numdistinct = 0            # Variable for counting the amount of distinct elements which have no equivalent elements in the list

    if A[0] == A[-1]:      # If the list has only 1 distinct value then 1 is returned.
        return 1
    for i in range(0, len(A)):     # The program goes through every element and checks its 2 neighbouring elements
        if A[i - 1] != A[i]:              # The indexed element is compared to the one before it, if it is not equal then either
            numdistinct = numdistinct + 1 # it is a fully distinct element, or it is the last element in a run of equal elements
                                          # so either way a distinct element should be added
        
    # Note that the 0th element is compared to the one to its right and the last element (index = -1), 
    # this works as the last element will always be different due to the list being sorted.

    return numdistinct