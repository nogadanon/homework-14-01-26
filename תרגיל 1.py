# start
x = int(input('Enter a number'))
if x == 0:
    print('קבוצה ריקה')
else:
    y = x
    while x != 0 :
        x = int(input('Enter a number'))
        if x<y and x != 0 :
            y = x
        else:
            y = y
    else:
        print(y)
# stop