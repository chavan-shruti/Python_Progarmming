
def CheckEven(No) :
    return (No%2==0)

#[1,2,3,4,5,6,7,8,9]
def filterX(Task , Elements) :
    Result = []       # rikami list

    for No in Elements : 
        Ret = Task(No)

        if  Ret == True :
          Result.append(No)  

    return Result      

def Increment(No) :
    return No+1 

#[2,4,6,8]
def mapX(Task , Elements) :
    Result = []

    for No in Elements :
         Ret = Task(No)

         Result.append(Ret)

    return Result      


def Addition(A,B) :
    return A+ B


#[3,5,7,9]
def reducedX(Task , Elements ):
    Ret = 0 

    for no in Elements :
        Ret = Task(Ret , no)   #task(ret , no)

    return Ret      
 



def main() :
    Data = [ 1,2,3,4,5,6,7,8,9 ]

    print("input data : ", Data)

    FData = list(filterX(CheckEven , Data))      # filterX (kay kam karych (task ), kam kashaya vr krych(element) )
    print("data after filter : ",FData)        #2 4 6 8 

    MData = list(mapX(Increment , FData ))
    print("data after map : ", MData )   # 3 5 7 9 

    RData = reducedX(Addition , MData)
    print("data after reduced : ",RData)  # 

   

if __name__ =="__main__" :
    main()


#