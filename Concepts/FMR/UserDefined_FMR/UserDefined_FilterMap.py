
def CheckEven(No) :
    return (No%2==0)

def filterX(Task , Elements) :
    Result = []       # rikami list

    for No in Elements : 
        Ret = Task(No)

        if  Ret == True :
          Result.append(No)  

    return Result      

def Increment(No) :
    return No+1 


def mapX(Task , Elements) :
    Result = []

    for No in Elements :
         Ret = Task(No)

         Result.append(Ret)

    return Result      



def main() :
    Data = [ 1,2,3,4,5,6]

    print("input data : ", Data)

    FData = list(filterX(CheckEven , Data))      # filterX (kay kam karych (task ), kam kashaya vr krych(element) )
    print("data after filter : ",FData)

    MData = list(mapX(Increment , FData ))
    print("data after map : ", MData )
   

if __name__ =="__main__" :
    main()


#