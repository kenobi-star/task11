def extract_firstwords(filename):
    words=[]
    with open(filename,'r') as f:
        for line in f:
            parts=line.strip().split()
            if parts:
                words.append(parts[0])
    return words
result=extract_firstwords('sample.txt')
print(result)
