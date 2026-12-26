# we requiree map from FMR 
# No**3 == cube of no  

import multiprocessing 
import time 
import os 

def SumCube(No) :
        Sum = 0 
        print("PID is : ",os.getpid())
        for i in range (1,No+1 ,1):
              Sum = Sum + ( i**3)

        return Sum       


def main():

      print("PID of main process is : ",os.getpid())
      
      start_time = time.perf_counter()

      Data =[1000000,2000000,3000000,4000000]
      Result =[]

      pobj =multiprocessing.Pool()   # hya pool madhe sglya process asnr

      Result = pobj.map(SumCube, Data )

      pobj.close()
      pobj.join()         
        
      end_time = time.perf_counter()
      print(Result)
      print(f"time required in : {end_time - start_time :.4f}")

if __name__ == "__main__" :
    main()