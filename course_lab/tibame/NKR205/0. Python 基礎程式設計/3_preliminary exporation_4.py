layer = 4
s1, s2, s3 = ' ', 'O', 'X'
i = 0

while i < layer:
    c1 = i
    count = (2 * layer -1) - 2 * i
    c2 = count * (1 - i % 2)
    c3 = count * (i % 2)
    line = s1 * c1 + s2 * c2 + s3 * c3
    print(line)
        
    i += 1