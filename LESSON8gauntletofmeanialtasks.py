import time

task = int(input("PRESS ENTER FOR NEXT TASK"))

if task ==2:
    for i in range(0,11):
        print(i)
        time.sleep(0.2)

    task = input("PRESS ENTER FOR NEXT TASK")

    for i in range(7,16):
        print(i)
        time.sleep(0.2)

    task = input("PRESS ENTER FOR NEXT TASK")

    for i in range(6,21,2):
        print(i)
        time.sleep(0.2)

    task = input("PRESS ENTER FOR NEXT TASK")

    for i in range(7,16,2):
        print(i)
        time.sleep(0.2)

    task = input("PRESS ENTER FOR NEXT TASK")

    for i in range(0,30,3):
        print(i)
        time.sleep(0.2)

    task = input("PRESS ENTER FOR NEXT TASK")

    for i in range(0,96,8):
        print(i)
        time.sleep(0.2)

    task = input("PRESS ENTER FOR NEXT TASK")

    for i in range(1,11):
        print(11-i)
        time.sleep(0.2)

if task == 1:
    num = 1
    while num!=11:
        print(num)
        num = num + 1
        time.sleep(0.2)

    task = input("PRESS ENTER FOR NEXT TASK")

    num = 7
    while num!=16:
        print(num)
        num = num + 1
        time.sleep(0.2)

    task = input("PRESS ENTER FOR NEXT TASK")

    num = 6
    while num!=22:
        print(num)
        num = num + 2
        time.sleep(0.2)

    task = input("PRESS ENTER FOR NEXT TASK")

    num = 7
    while num!=17:
        print(num)
        num = num + 2
        time.sleep(0.2)

    task = input("PRESS ENTER FOR NEXT TASK")

    num = 0
    while num!=30:
        print(num)
        num = num + 3
        time.sleep(0.2)

    task = input("PRESS ENTER FOR NEXT TASK")

    num = 0
    while num!=96:
        print(num)
        num = num + 8
        time.sleep(0.2)

    task = input("PRESS ENTER FOR NEXT TASK")

    num = 10
    while num!=0:
        print(num)
        num = num - 1
        time.sleep(0.2)