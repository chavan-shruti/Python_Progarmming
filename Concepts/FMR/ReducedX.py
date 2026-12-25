from functools import reduce

CheckEven = lambda No : No%2 == 0
    

Increment= lambda No : No+1
      

Addition = lambda A,B : A + B
      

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