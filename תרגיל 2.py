# start
from cmath import nan

i = 0
sum = 0
max = 0
min = 0

while i < 10 :
    x = int(input('Enter a grade'))
    if x >= 0 and x <= 100:
        i += 1
        sum += x
        if x < min :
            min = x
        if x > max :
              max = x
else:
    average = sum / i
    print (min)
    print(max)
    print (average)

# stop
