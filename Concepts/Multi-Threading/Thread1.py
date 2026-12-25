#process : own resources ( separate cpu , memory , file oi  for every process): used for cpu intensification : communicates using IPC 
#thread : sharerd resources (shared cpu , memory , file io for ervey thread ) : for io -bound operation  : parallel execution


#in python = exception (aatikraman of procrss )
#in c, c++ = segmentation fault 

import threading 

def main():
    print(" TID of main thread : ",threading.get_ident())



if __name__ == "__main__" :
    main()

#thread has unique id : TID , get_ident() gives TID
