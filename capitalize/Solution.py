

# Complete the solve function below.
def solve(s):
    return ' '.join(
        word if not word or word[0].isdigit() else word.capitalize() for word in s.split(' '))
