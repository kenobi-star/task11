with open('a.txt','r') as src,open('b.txt','w') as dst:
    for line in src:
        dst.write(line)
