# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
for _ in range(n):
    a = int(input())
    aset = set(map(int, input().split()))
    b = int(input())
    bset = set(map(int, input().split()))
    if(aset.issubset(bset)):
        print("True")
    else:
        print("False")
