import time 
import multiprocessing 

def SumEven(No):
    Sum = 0
    print("Sum even thread started ")
    for i in range (2,No,2) :
        Sum = Sum + i 

    print("Summation of even elements is : ",Sum)


def SumOdd(No):
    Sum = 0
    print("Sum odd thread started ")
    for i in range (1,No,2) :
        Sum = Sum + i 

    print("Summation of odd elements is : ", Sum)


def main():
    print("main thread started ")

    start_time = time.perf_counter()
    t1 = multiprocessing .Process(target= SumEven , args = (9000,))
    t2 = multiprocessing. Process(target = SumOdd , args = (9000, ))

    t1.start()
    t2.start()

    end_time = time.perf_counter()

    t1.join()
    t2.join()

    # hya point lach join karav lagnr becoz time task cha difference pahije 

    print(f"Time Required : {end_time-start_time :.4f}")

    print("main thread terminated... ")
  

if __name__ == "__main__" :
    main()
