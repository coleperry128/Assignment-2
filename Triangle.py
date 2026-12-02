# Triangle

def findtriangle(A):
    # First we sort the list (insertion sort), as the p, q and r we are looking for must satisfy p < q < r, so we can cut down on the amount of triplets we must check.
    for i in range(1, len(A)):          # Start with the 2nd element (index 1) because we compare it with the first element
        n = A[i] # This is the value of the current (ith) element that we will swap with the left elements left of it (if out of order)
        j = i - 1
        
        while j >= 0 and n < A[j]:      # Comparing the n element with the one to its left and making sure its not a negative index (which would mean the last element of the list)
            A[j+1] = A[j]               # Do the swap
            j = j - 1                   # Move on to the next element to the left
        A[j+1] = n                      # Finally move the ith element to the position where it's in order compared to whats left of it

    # We first look through the list and for every element we set that to our p, and check elements q's that work.
    # We also only need to check up until the 3rd last element, as there needs to be 2 elements less to p's right which are less than p.
    for i in range(0, (len(A) - 2)):
        p = A[i]
        for n in range(i + 1, (len(A) - 1)):   # We do a similar check for potential q's as we do for p's
            q = A[n]
            for k in range(n + 1, (len(A))):    # Again going through possible r's
                r = A[k]
                if p + q > r and q + r > p and r + p > q:    # Checking the candidate triplet if it is triangular
                    return 1

    return 0