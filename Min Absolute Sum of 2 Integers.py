# Min Absolute Sum of 2

def findabsminpair(A):
    if len(A) == 1:       # Returns none if an invalid input of a list of length 1 is given
        return "None"
    # First sort the list using insertion sort.
    for i in range(1, len(A)):          # Start with the 2nd element (index 1) because we compare it with the first element
        n = A[i] # This is the value of the current (ith) element that we will swap with the left elements left of it (if out of order)
        j = i - 1
        
        while j >= 0 and n < A[j]:      # Comparing the n element with the one to its left and making sure its not a negative index (which would mean the last element of the list)
            A[j+1] = A[j]               # Do the swap 
            j = j - 1                   # Move on to the next element to the left
        A[j+1] = n                      # Finally move the ith element to the position where it's in order compared to whats left of it

    # Next we compare elements from either side of the list and find their absolute sum.
    a = 0          # Left pointer
    z = -1         # Right pointer
    min = abs(A[0] + A[-1])   # Starts the min as the absolute sum of the first and last elements as this is guarnteed to not be the smallest min.
    while True:
        if a + abs(z) == len(A):   # Stops searching for min once the two indexs meet.
            return min
        if abs(A[a] + A[z]) <= min:
            min = abs(A[a] + A[z])    # Record the current pair as the new min.
            if min == 0:      # Min cannot get any smaller than 0 so if it is we stop looking
                return min
        if A[a] + A[z] < 0:   # If the sum is less than zero then move the first index forward so that it is less negative
            a = a + 1
        elif A[a] + A[z] > 0: # Likewise for second element to make it less positive
            z = z - 1
