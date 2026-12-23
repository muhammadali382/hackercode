from collections import Counter

shoe_count = int(input())
stock = Counter(map(int, input().split()))
customer_count = int(input())

revenue = 0

for _ in range(customer_count):
    size, price = map(int, input().split())

    if stock[size] > 0:
        stock[size] -= 1
        revenue += price

print(revenue)
