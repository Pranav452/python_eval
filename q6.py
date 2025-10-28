#sum squares of numbers from 1 to 10 million: Using normal loop


sum = 0
for i in range(1, 10000001):
    sum += i**2
print(sum)



#sum squares of numbers from 1 to 10 million: Using multithreading
import threading
def sum_squares(start, end):
    sum = 0
    for i in range(start, end):
        sum += i**2
    return sum

threads = []
for i in range(1, 10000001, 1000000):
    threads.append(threading.Thread(target=sum_squares, args=(i, i+1000000)))
threads.start()

