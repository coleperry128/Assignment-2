# Find Distinct

def finddist(A):
    # First we check if the list is empty as it will not function with this algorithm
    if len(A) == 0:
        return 0
    # We do similar for a list of length 1
    if len(A) == 1:
        return 1
    # And again if length of the list is 2
    if len(A) == 2:
        if A[0] != A[1]:
            return 2
        else:
            return 1
    
    # Sort the list using insertion sort
    for i in range(1, len(A)):          # Start with the 2nd element (index 1) because we compare it with the first element
        n = A[i] # This is the value of the current (ith) element that we will swap with the left elements left of it (if out of order)
        j = i - 1
        
        while j >= 0 and n < A[j]:      # Comparing the n element with the one to its left and making sure its not a negative index (which would mean the last element of the list)
            A[j+1] = A[j]               # Do the swap
            j = j - 1                   # Move on to the next element to the left
        A[j+1] = n                      # Finally move the ith element to the position where it's in order compared to whats left of it

    # Now count the distinct values
    numdistinct = 0            # Variable for counting the amount of distinct values

    if A[1] == A[-1]:      # If the list has only 1 distinct value then 1 is returned.
        return 1
    for i in range(0, len(A)):     # The program goes through every element and checks its 2 neighbouring elements
        if A[i - 1] != A[i]:              # The indexed element is compared to the one before it, if it is not equal then either
            numdistinct = numdistinct + 1 # it is a fully distinct element, or it is the last element in a run of equal elements
                                          # so either way a distinct element should be added

    return numdistinct
