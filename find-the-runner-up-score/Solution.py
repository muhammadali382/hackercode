if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    x = max(arr)
    a = set(arr)
    a.remove(x)
    print(max(a))
