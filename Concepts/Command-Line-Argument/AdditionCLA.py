#sys module is used for CLA 

import sys 

def main():
     No1 = sys.argv[0]
     No2 = sys.argv[1]

     ans = No1+No2
      
     print("addition is :", ans)

if __name__ =="__main__" :
    main()


#argv[0]  : contains file name 

#python CommandLine3.py    11              21             pune
#       sys.argv[0]       sys.argv[1]     sys.argv[2]    sys.argv[3]
#       <---------------len(sys.argv)------------------------------->