#python demo.py --h  (help )
#python demo.py --u  (mi file la kas use karu)

#--h , --u are flags 


import sys 



def main():

    if (len(sys.argv) == 1) :
         print("unable to proceed ")
         print("use --h for getting help !")
         print("use --u fro getting usag of a file ")
         return 


    if(len(sys.argv)==2) : 

        if(sys.argv[1]=="--h" or sys.argv[1]== "--H"):
            print("for division enter 2 numbers separated by space")
            print(f"Example: python {sys.argv[0]} 21 7 ")
            return 


        elif(sys.argv[1]=="--u" or sys.argv[1] == "--U") :
            print(f"Usage : python {sys.argv[0]} 21 7 ")
            print("First argument : any integer ")
            print("Second argument : any integer ")
            return 


        else :
            print("Invalid flag , use either --u or --h flag  ")
            return     
                
     

    if(len(sys.argv) != 3 ):                        
        print("inavlid no of arguments ")
        return 

    print("-"*70)
    print("------------------------Marvellous_Automation_System-------------------")
    print("-"*70)

    No1 = int (sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1/No2

    print("Division is : ",Ans) 

    
    print("-"*70)
    print("------------------------Thank-You -------------------------------------")
    print("-"*70)



if __name__ == "__main__":
    main()
