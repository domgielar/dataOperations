def even(num):
     if num%2 ==0:
        return True

print(even(24))

even1=lambda num:num%2==0

print(even1(12))

#----------------------------------------------


def addition(x,y,z):
    return x+y+z

print(addition(12,13,14))

addition1 = lambda x,y,z:x+y+z
print(addition1(12,13,14))