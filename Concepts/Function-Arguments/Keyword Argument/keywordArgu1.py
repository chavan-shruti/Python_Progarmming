




def Display(name , marks, age ) :     #but NOT here , we cant decide Datatype by just looking variable name      
    print("Student name : ",name) 
    print("Student marks : ",marks)
    print("Student age : ", age)

def main() :
     Display( age = 11 ,name = "Shru" ,marks =  23)    #hita data type olkha yetat 
     Display(name = "Dhiren " , age = 24 , marks = 34 )
    
    # Display(marks= 68.43 , name =" Aishu "  ,  12 )   , apn python la olkh paramter mhu shkt NHI 
     


if __name__ =="__main__" :
    main()

#paramter chya ali kad "KEYWORD " taku shkto  
#positinal arugu madhe sequence chi gadbad jali ki output chuku shkto 

#for Positional Argu == Must follow sequence of Argu
# for Keyword Argu == no need to follow sequence 

# parameter must be all keyword or all positional 

# for keyword agru : parameter che nava mahiti pahije  compulsory 
# module madhlya , function che parameter mahiti naste ,, tf refer DOCUMENTATION OF PYTHON use kr 