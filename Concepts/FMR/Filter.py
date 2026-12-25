def CheckEven(No) : 
     return (No%2==0)

def main() :
     Data = [1,2,3,4,5,6]

     print("Input data : ",Data)

     FData =list(filter(CheckEven , Data ))

     print("Data After Filter : ",FData )

if __name__ == "__main__" :
     main()


     #filter chya function la lagnara function always must return boolean 
     #filter  la type cast karav lagt , jya data type madhe pahije tyat 