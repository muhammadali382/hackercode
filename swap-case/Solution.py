def swap_case(s):
    s = [x.lower() if x.isupper() else x.upper() for x in s]
    return ''.join(s)

