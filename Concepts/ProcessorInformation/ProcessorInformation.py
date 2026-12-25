#platform (os) dependent code 
# program to check the configuration of laptop 
#ps- processor (inbuild module )

#core i5 : core -1. logical 2.physically  


import platform 
import psutil 

print("Processor : ",platform.processor())
print("Architecture : ", platform.machine())

#info abt core
print("Physical core : ",psutil.cpu_count(logical=False))
print("Logical core : ",psutil.cpu_count(logical=True))

#info abt RAM
RAM = psutil.virtual_memory()
print("Total RAM : ", RAM.total/(1024**3) ,"GB")

#info abt Hardisk
HDD = psutil.disk_usage("/")
print("Total disk size : ",HDD.total/(1024**3),"GB")
print("Used disk size : ",HDD.used/(1024**3),"GB")
print("Free disk size : ",HDD.free/(1024**3),"GB")


# / = root of hardisk