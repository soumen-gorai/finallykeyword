# finally keyword
try:
    l=[1,5,6,7]
    i=int(input("enter the index: "))
    print(l[i])
except:
    print("some error occurred")
finally:
    print("i am always executed")#this line alway print #this line also print like print statement. 
#if i put write index then print try and finally, if i put wrong then except and finally.

#finally keyword effectively shown on function when i write any print statement in fuction does not print but if i write finally it always print
def func1():
    try:
         l=[1,5,6,7]
         i=int(input("enter the index: "))
         print(l[i])
         return 1
    except:
         print("some error occurred")
         return 0
    finally:
         print("i am always executed")
print("its good")#doesnot executed
x = func1()
print(x)
#if i put right index then print try and finally but print statement not executed , if am put wrong then except and finally executed print not 