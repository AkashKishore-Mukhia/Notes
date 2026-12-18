# - Create a thread without using any class

# from threading import *

# def display():
#     print(current_thread().name)
#     for i in range(5):
#         print('display method')

# t = Thread(target=display)
# t.start()

# print(current_thread().name)
# for i in range(5, 11):
#     print('main method')


# output: 
# Thread-1 (display)
# display method
# display method
# display method
# display method
# MainThread
# main method
# main method
# main method
# main method
# main method
# main method
# display method

# - Create a thread with extending the thread class

# from threading import *
# class myThread(Thread):
#     # overriding the run method in Thread class
#     def run(self):
#         for i in range(5):
#             print('Child Thread', current_thread().name)

# t = myThread()
# t.start()

# for i in range(5):
#     print('Thread', current_thread().name)


# output
# Child Thread Thread-1
# Thread MainThread
# Child Thread Thread-1
# Thread MainThread
# Child Thread Thread-1
# Thread MainThread
# Child Thread Thread-1
# Thread MainThread
# Child Thread Thread-1
# Thread MainThread



# - Create a thread without extending the thread class

# from threading import *
# class myThread:
#     # overriding the run method in Thread class
#     def m1(self):
#         for i in range(5):
#             print('Child Thread', current_thread().name)

# obj = myThread()
# t = Thread(target=obj.m1)
# t.start()

# for i in range(5):
#     print('Thread', current_thread().name)

# output
# Child Thread Thread-1 (m1)
# Thread MainThread
# Thread MainThread
# Thread MainThread
# Child Thread Thread-1 (m1)
# Thread MainThread
# Thread MainThread
# Child Thread Thread-1 (m1)
# Child Thread Thread-1 (m1)
# Child Thread Thread-1 (m1)


# from threading import *
# import time

# def doubles(nums):
#     for num in nums:
#         time.sleep(1)
#         print(num * 2)

# def square(nums):
#     for num in nums:
#         time.sleep(1)
#         print(num * num)

# nums = [2,4,5,7,3]

# start_time = time.time()

# doubles(nums)
# square(nums)

# end_time = time.time()

# print('total time took: ', round(end_time - start_time, 1))

# output
# 4
# 8
# 10
# 14
# 6
# 4
# 16
# 25
# 49
# 9
# total time took:  10.0

# from threading import *
# import time

# def doubles(nums):
#     for num in nums:
#         time.sleep(1)
#         print(num * 2)

# def square(nums):
#     for num in nums:
#         time.sleep(1)
#         print(num * num)

# nums = [2,4,5,7,3]

# start_time = time.time()

# t = Thread(target=doubles, args=(nums,))
# t.start()
# square(nums)
# t.join()

# end_time = time.time()

# print('total time took: ', round(end_time - start_time, 1))

# output
# 4
# 4
# 16
# 8
# 25
# 10
# 49
# 14
# 9
# 6
# total time took:  5.0



