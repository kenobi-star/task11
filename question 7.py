msg=input()
with open('history.log','a') as f:
    f.write(msg+'\n')
