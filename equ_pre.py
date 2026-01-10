def equation(a, b):
    """ résolution de ax+b = 0   """
    if a != 0:
        print("c est une equation de premier degre")
        x = -b/a
        print(f"x = {x}")
    elif b == 0:
        print("tous les nombres sont solutions")
    else:
        print("pas de solution")
         

while True:
    a, b = int(input("a =  ")), int(input("b =  "))
    equation(a, b)
         
 