with open('story.txt','r') as f:
    line_no=1
    for line in f:
        count=len(line.split())
        print(f"Line {line_no}: {count} words")
        line_no+=1
