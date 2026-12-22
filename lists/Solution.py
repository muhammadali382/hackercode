if __name__ == '__main__':
    N = int(input())
    a = []
    for _ in range(N):
        inx = input().split()
        if inx[0] == 'insert':
            a.insert(int(inx[1]), int(inx[2]))
        elif inx[0] == 'remove':
            a.remove(int(inx[1]))
        elif inx[0] == 'append':
            a.append(int(inx[1]))
        elif inx[0] == 'sort':
            a.sort()
        elif inx[0] == 'reverse':
            a.reverse()
        elif inx[0] == 'pop':
            a.pop()
        elif inx[0] == 'print':
            print(a)
            
