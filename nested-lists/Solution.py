if __name__ == '__main__':
    student = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        student.append([name, score])
    grades = [s[1] for s in student]
    lowest = min(grades)
    slow = min(g for g in grades if g!=lowest)
    names = [s[0] for s in student if s[1]==slow]
    names.sort()
    print(*names, sep='\n')
