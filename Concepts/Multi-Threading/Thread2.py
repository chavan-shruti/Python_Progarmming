#process : own resources ( separate cpu , memory , file oi  for every process): used for cpu intensification : communicates using IPC 
#thread : sharerd resources (shared cpu , memory , file io for ervey thread ) : for io -bound operation  : parallel execution


#in python = exception (aatikraman of procrss )
#in c, c++ = segmentation fault 

import threading 

def demo():
        print(" inside demo : ",threading.get_ident())


def main():
    print(" inside main : ",threading.get_ident())
    demo()



if __name__ == "__main__" :
    main()

#thread has unique id : TID , get_ident() gives TID
