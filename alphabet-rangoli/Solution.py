def print_rangoli(size):
    # your code goes here
    width = size* 4 -3
    lines=[]
    a=[chr(a+97) for a in range(size)]
    for i in range(size):
        pattern = '-'.join(a[size-1:i:-1] + a[i:size])
        lines.append(pattern.center(width,'-'))
    
    print('\n'.join(lines[::-1] + lines[1:]))
