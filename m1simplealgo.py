def sum_interative(n):
    total = 0
    for i in range(1, n+1):
        total += i
        return total

    def sum_formula(n):
        return n * (n + 1) // 2
    print(sum_interative(10))  # O(n)
    print(sum_formula(10)) # 0(1)
