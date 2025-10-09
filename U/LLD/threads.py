# import threading

# def print_numbers():
#     for i in range(5):
#         print(i)
        
# t1 = threading.Thread(target=print_numbers)
# t2 = threading.Thread(target=print_numbers)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

from multiprocessing import Process, freeze_support

def print_numbers():
    for i in range(5):
        print(i)
        
if __name__ == '__main__':
    freeze_support()
    
    p1 = Process(target=print_numbers)
    p2 = Process(target=print_numbers)
    
    p1.start()
    p2.start()
    
    p1.join()
    p2.join()

