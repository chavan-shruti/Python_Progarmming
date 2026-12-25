import time 
import threading 

def SumEven(No):
    Sum = 0

    for i in range (2,No,2) :
        Sum = Sum + i 

    print("Summation of even elements is : ",Sum)


def SumOdd(No):
    Sum = 0

    for i in range (1,No,2) :
        Sum = Sum + i 

    print("Summation of odd elements is : ", Sum)


def main():
    start_time = time.perf_counter()
    SumEven(9000000)
    SumOdd(9000000)
    end_time = time.perf_counter()

    print(f"Time Required : {end_time-start_time :.4f}")
  

if __name__ == "__main__" :
    main()