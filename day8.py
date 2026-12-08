seed = "hrcqnwdf"
start = 100000000001454
length = 16
password = "" 

for i in range(length):
    p = start + i

    while p > len(seed):

        N = 1 
        while len(seed) + N * (N + 1) // 2 < p:
            N += 1 

        old_end = len(seed) + (N - 1) * N // 2
        k = p - old_end - 1 

        p = 2 * N - 1 - k

    password += seed[p-1]
print(password)
