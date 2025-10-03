def LRS(a, b):
    n = len(a)
    m = len(b)
    
    c = [[0] * (m + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i-1] == b[j-1] and i != j:
                c[i][j] = 1 + c[i-1][j-1]
            else:
                c[i][j] = max(c[i-1][j], c[i][j-1])
    
    # Reconstruct the subsequence
    i, j = n, m
    lrs = []
    while i > 0 and j > 0:
        if a[i-1] == b[j-1] and i != j:
            lrs.append(a[i-1])
            i -= 1
            j -= 1
        elif c[i-1][j] > c[i][j-1]:
            i -= 1
        else:
            j -= 1
    
    lrs.reverse()
    print("Length of Longest Repeated Subsequence is:", c[n][m])
    print("Longest Repeated Subsequence is:", "".join(lrs))


string = input("Enter the string: ")
LRS(string, string)
