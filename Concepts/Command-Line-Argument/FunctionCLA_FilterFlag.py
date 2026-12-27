#python demo.py --h  (help )
#python demo.py --u  (mi file la kas use karu)

import sys 



def main():

    if (len(sys.argv) == 1) :
         print("unable to proceed ")
         print("use --h for getting help !")
         print("use --u fro getting usag of a file ")
         return 
        
     

    if(len(sys.argv) != 3 ):                        
        print("inavlid no of arguments ")
        return 

    No1 = int (sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1/No2

    print("Division is : ",Ans) 


if __name__ == "__main__":
    main()

