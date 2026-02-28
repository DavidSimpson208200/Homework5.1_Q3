def solvecubic(a,b,c,d):
    ap = -b**3/(27*a**3) + (b*c)/(6*a**2) - d/(2*a)
    bp = c/(3*a) - b**2/(9*a**2)
    cp = -b/(3*a)
    x = (ap+(ap**2+bp**3)**(1/2))**(1/3) + (ap-(ap**2+bp**3)**(1/2))**(1/3) + cp
    return x.real
a = float(input("Enter your a : "))
b = float(input("Enter your b : "))
c = float(input("Enter your c : "))
d = float(input("Enter your d : "))
print("The root of the cubic is : ",solvecubic(a,b,c,d))