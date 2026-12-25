
def Addition(No1 , No2)  :
       result = None
       result = No1 + No2 
       return result 




def main() :
    Ans = Addition(10,11) 
    print(Ans)

    Ans = Addition(10.2 , 34.3)
    print(Ans)

    Ans=Addition("Jay", "Ganesh")
    print(Ans)

if __name__ =="__main__" :
    main()

#every function in python is generic 



#result = None , pvm la sngtoy , hita kon yenar ahe te mhiti nhi pn kon tri yenar ahe = None
#result = 0 , generic code                  becoz python is loosly coupled and dyanmicaly typed 