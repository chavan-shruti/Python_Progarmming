#process : own resources ( separate cpu , memory , file oi  for every process): used for cpu intensification : communicates using IPC 
#thread : sharerd resources (shared cpu , memory , file io for ervey thread ) : for io -bound operation  : parallel execution


#in python = exception (aatikraman of procrss )
#in c, c++ = segmentation fault 

# capital letter = class 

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

    SumEven(900000000)
    SumOdd(900000000)

  

if __name__ == "__main__" :
    main()

#thread has unique id : TID , get_ident() gives TID
# t1 is child thread of main thread 