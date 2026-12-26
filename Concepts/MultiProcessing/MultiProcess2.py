 
import multiprocessing 
import os 

def SumEven():
     print("Sum even process  started with pid :  ",os.getpid())
     print("PPID of parent of sumeven function is : ",os.getppid())
  


def SumOdd(): 
    print("Sum odd process started with pid :  ",os.getpid())
    print("PPID of parent of sumodd function is : ",os.getppid())
   

def main():
    print("main process started with pid : ", os.getpid())
    print("PID of parent process of main process is : ",os.getppid())  # cmd cha pid yenar 

   
    t1 = multiprocessing .Process(target= SumEven )
    t2 = multiprocessing. Process(target = SumOdd )

    t1.start()
    t2.start()

    
    t1.join()
    t2.join()

    print("main process terminated... ")
  

if __name__ == "__main__" :
    main()
