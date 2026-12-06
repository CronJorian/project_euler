from helpers.primes import sieve_atkin

memory = [2, 3, 5, 7, 9, 11, 13]
max_check = 13

primes = set(sieve_atkin(10_000_000))
min_prime = None
for prime in primes:
    s = str(prime)
    for d in range(10):
        if s.count(str(d)) >= 2:
            strikes = 0
            for rd in range(10):
                pp = str(prime).replace(str(d), str(rd))
                if str(int(pp)) != pp or int(pp) not in primes:
                    strikes += 1
                if strikes > 2:
                    break
            if strikes <= 2 and (not min_prime or prime < min_prime):
                min_prime = prime
print(min_prime)
