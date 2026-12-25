from functools import reduce

def CheckEven(No) : 
     return (No%2==0)

def Increment(No) :
      return No+1 

def Addition(A,B) :
     return A+B 

def main() :
     Data = [1,2,3,4,5,6]

     print("Input data : ",Data)

     #FILTER 
     FData =list(filter(CheckEven , Data ))
     print("Data After Filter : ",FData )


      #MAP
     MData = list(map(Increment , FData))
     print("Data After Map : " , MData)

     #Reduced 
     RData = (reduce(Addition , MData))
     print("Data after Reduced : ", RData)



if __name__ == "__main__" :
     main()


     #filter ->Map 
     #Map - sglyana vr operations honar like (increment by 1 )

     #reduced : (user)uh should provide 2 paramtere , (python)we will return only 1 parameter 
     # reduced is placed in inbuild functools Module