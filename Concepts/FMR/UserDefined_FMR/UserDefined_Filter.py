
def CheckEven(No) :
    return (No%2==0)

def filterX(Task , Elements) :
    Result = []       # rikami list

    for No in Elements : 
        Ret = Task(No)

    if  Ret == True :
        Result.append(No)  

    return Result      





def main() :
    Data = [ 1,2,3,4,5,6]

    print("input data : ", Data)

    FData = list(filterX(CheckEven , Data))      # filterX (kay kam karych (task ), kam kashaya vr krych(element) )
    print("data after filter : ",FData)

   

if __name__ =="__main__" :
    main()


    #elements madhe aslyala data la travle karychy iteration lagnr 
    #task : checkeven will return true if even and false if odd 
    # (True data) dilyala  true data la ektra karyla ek rikama list lagnr 