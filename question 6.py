with open('numbers.txt','r') as src,open('squared.txt','w') as dst:
    for line in src:
        num=int(line.strip())
        dst.write(str(num*num)+'\n')
