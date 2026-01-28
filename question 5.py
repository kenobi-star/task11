with open('employees.txt','r') as src,open('management.txt','w') as dst:
    for line in src:
        if 'Python' in line:
            dst.write(line)

