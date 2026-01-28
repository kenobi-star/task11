with open('input.txt','r') as src,open('output.txt','w') as dst:
    for line in src:
        dst.write(line.upper())
