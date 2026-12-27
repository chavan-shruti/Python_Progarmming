import sys 

def main():

    #filter (argu kami/jast padat astil tr program run honar nahi  )
    if(len(sys.argv) != 3 ):
        print("inavlid no of arguments ")
        return 

    No1 = int (sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1/No2

    print("Division is : ",Ans) 


if __name__ == "__main__":
    main()



#IndexError: list index out of range , if ek ch CLA dili , we need 2 argu 
#this exception can be handlled by by filter 