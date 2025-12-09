def solve(n, k):
    result = []
    while n > 0:
        result.append(n % k)
        n //= k
    return sum(result)