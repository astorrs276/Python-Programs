def solve(stones):
    stones.sort()
    while len(stones) > 1:
        a = stones.pop()
        b = stones.pop()
        if a != b:
            stones.append(abs(a - b))
    return 0 if len(stones) == 0 else stones[0]