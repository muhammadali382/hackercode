def count_substring(string, sub_string):
    count = 0
    for i,j in enumerate(string):
        if sub_string[0]==string[i]:
            if sub_string == string[i:len(sub_string)+i]:
                count +=1
    return count

