from concurrent.futures import ThreadPoolExecutor
import threading
import time

def func(seconds):
    print(f"Sleeping for {seconds} seconds")
    time.sleep(seconds)

def main():    
    t1 = threading.Thread(target=func, args=[4])
    t2 = threading.Thread(target=func, args=[2])
    t3 = threading.Thread(target=func, args=[1])


    time1 = time.perf_counter()
    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()
    time2 = time.perf_counter()

    print(time2-time1)

def poolingDemo():
    with ThreadPoolExecutor() as executer:
        # future1 = executer.submit(func, 3)
        # print(future1.result())
        l = [3, 5, 1, 2]
        results = executer.map(func, l)
        for result in results:
            print(result)

poolingDemo()