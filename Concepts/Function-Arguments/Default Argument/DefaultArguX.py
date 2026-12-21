
def Area(Radius , PI=3.14) :           #default PI = 3.14 
    Result = None ;    # data typde of result tharla nahi = none
    Result = PI * Radius * Radius
    return Result 




def main() :
    ans = Area(10.5 )
    print(ans)

    ans = Area( 3.14 , 10.5 )
    print(ans)

    ans= Area(PI=7.5 , Radius= 10.5 )
    print(ans)
        


if __name__ == "__main__" :
    main()




#default PI = 3.14  ,
#default argu kad bagun kalat ki to default karan tyachya prototype madhe argu initialised asto 
# default agu madhe (parameter dila tr toch consider hto , but jara param dila nahi tr techi default value consider hoti )      