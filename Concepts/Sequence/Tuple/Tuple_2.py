
#we cannot MODIFY tuple 


Data = (10,20,30,40)

print(Data)

Data[0] = 11         #ERROR   #list ahe tf can be updated 
Data[2] =44          #ERROR

Data.append(50)    # eRROR 

print(Data)


#compile time error : syntax error
#runtime error : semantic error 