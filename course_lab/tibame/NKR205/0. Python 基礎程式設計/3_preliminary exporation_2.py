layer = 10
lsymbol, rsymbol = ' ', 'O'
i = 0
while i < layer:
    lcount = i
    rcount = layer - i
    print(lsymbol * lcount + rsymbol * rcount)
    i += 1