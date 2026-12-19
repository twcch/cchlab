layer = 10
s1, s2 = ' ', 'O'
i = 0
while i < layer:
    c1 = i
    c2 = (2 * layer - 1) - 2 * i
    line = s1 * c1 + s2 * c2
    print(line)
    i += 1