#sys module is used for CLA 

import sys 

def main():
    print(len(sys.argv))  # lenght file name 
    print(type(sys.argv))


if __name__ =="__main__" :
    main()


#argv[0]  : contains file name 