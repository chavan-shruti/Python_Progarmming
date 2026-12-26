import os 


def demo():
    print("PID is : ",os.getpid())

    

print("PID is : ",os.getpid())
demo()




# parent id remain same for every execution of program until n unless apn cmd band krun chalu kral 
#we cant access grand parent pid (which is vscode )
# only pid gets changed 

#multiple process -> multiple address space --> netwoeking trafiing increase ---> load 

#PPID : parent process id 
#PID : process id 

# comond prompt itself is process : it is parent process of every python program 
#cmd = shell 