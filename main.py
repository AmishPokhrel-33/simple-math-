import math
def perpendicular_distance(a,b,c,x,y):
    numenerator = a*x + b*y + c
    denominator = math.sqrt(a**2+b**2)
    
    if denominator == 0:
        print("Output doesnot exist")
    else:
        return abs(numenerator/denominator)


def paralell_distance(a,b,c1,c2):
    numenerator = c1 - c2
    denominator = math.sqrt(a**2+b**2)

    if denominator == 0:
        print("Error")
    else:
        return abs(numenerator/denominator)

paralleldistance = paralell_distance(3,4,-5,-45/2)
print("The distance is ",distance)