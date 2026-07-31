##print 1-10 prime-numbers ..
for i in range(2,10):
    for num in range(2,i):
        if i % num == 0:
            break
        else:
            print(i)

for i in range(2,10):
    for num in range(2,i):
        if i % num == 0:
            break
    else:
        print(i)            