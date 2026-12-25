#process : own resources ( separate cpu , memory , file oi  for every process): used for cpu intensification : communicates using IPC 
#thread : sharerd resources (shared cpu , memory , file io for ervey thread ) : for io -bound operation  : parallel execution


#in python = exception (aatikraman of procrss )
#in c, c++ = segmentation fault 

# capital letter = class 

import threading 

def demo():
        print(" inside t1 thread : ",threading.get_ident())

def fun():
     print("inside t2 thread  : ", threading.get_ident())        


def main():
    print(" inside main thread : ",threading.get_ident())
    t1 = threading.Thread(target=demo)
    t2= threading.Thread(target=fun)

    t1.start()
    t2.start()


if __name__ == "__main__" :
    main()

#thread has unique id : TID , get_ident() gives TID
# t1 is child thread of main thread 