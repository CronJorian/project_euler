def sieve_atkin(limit):
    isPrime = [False] * (limit + 1)

    if limit > 2:
        isPrime[2] = True
    if limit > 3:
        isPrime[3] = True

    for x in range(1, int(limit**0.5) + 1):
        for y in range(1, int(limit**0.5) + 1):
            # condition 1
            n1 = (4 * x**2) + (y**2)
            if n1 <= limit and (n1 % 12 == 1 or n1 % 12 == 5):
                isPrime[n1] = not isPrime[n1]

            # condition 2
            n2 = (3 * x**2) + (y**2)
            if n2 <= limit and n2 % 12 == 7:
                isPrime[n2] = not isPrime[n2]

            # condition 3
            n3 = (3 * x**2) - (y**2)
            if x > y and n3 <= limit and n3 % 12 == 11:
                isPrime[n3] = not isPrime[n3]

    for i in range(5, int(limit**0.5) + 1):
        if not isPrime[i]:
            continue
        for j in range(i**2, limit + 1, i**2):
            isPrime[j] = False

    return [prime for (prime, valid) in enumerate(isPrime) if valid]
