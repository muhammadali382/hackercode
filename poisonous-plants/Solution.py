def poisonousPlants(p):
    n = len(p)
    stack = []  # stack to hold (plant pesticide, days survived)
    max_days = 0

    for pesticide in p:
        days = 0

        # While the top of the stack has pesticide >= current
        while stack and pesticide <= stack[-1][0]:
            days = max(days, stack.pop()[1])

        # If the stack is not empty, the current plant will die one day after the max days of left plants
        if stack:
            days += 1
        else:
            days = 0  # survives indefinitely

        max_days = max(max_days, days)
        stack.append((pesticide, days))

    return max_days

# Example Usage
if __name__ == '__main__':
    n = int(input())
    p = list(map(int, input().split()))
    print(poisonousPlants(p))
