#server ahe only  keep functions  , no lambdas  

def filterX(Task , Elements) :
    Result = []       # rikami list

    for No in Elements : 
        Ret = Task(No)

        if  Ret == True :
          Result.append(No)  

    return Result      


def mapX(Task , Elements) :
    Result = []

    for No in Elements :
         Ret = Task(No)

         Result.append(Ret)

    return Result      


def reducedX(Task , Elements ):
    Ret = 0 

    for no in Elements :
        Ret = Task(Ret , no)   #task(ret , no)

    return Ret      
 