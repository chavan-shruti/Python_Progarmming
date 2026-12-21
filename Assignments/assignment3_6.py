#write a program to display 
#DATA TYPE
# MEMORY ADDRES
#SIZE OF VARIABLES IN BYTES

import sys 

a = [ 11 , 21 , 31 ,101]
b = a 

print(type(a) , type(b))
print(id(a) , id (b))
print(sys.getsizeof(a)) 