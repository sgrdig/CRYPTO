import random 
import math

class euclide_etendu:
    def __init__(self , a : int ,b: int ):
        self.a = a 
        self.b = b
        self.coef_bezout_u : int 
        self.coef_bezout_v : int 
    def pgcd(self) -> int  :

        a, b = self.a, self.b
        while b != 0:
            a, b = b, a % b
        print(a)
        return abs(a)  

    def ppcm(self) -> int : 
        pgcd = self.pgcd()
        if  pgcd == 0  :
            AssertionError("pgcd in ppcm")
        return abs(self.a * self.b) // pgcd
    
    def bezout(self):
        r0: int = self.a
        r1: int = self.b
        v0: int = 0
        v1: int = 1

        while r1 != 0:
            q = r0 // r1
            r0, r1 = r1, r0 - q * r1
            v0, v1 = v1, v0 - q * v1

        pgcd = r0
        v = v0
        u = (pgcd - self.b * v) // self.a 

        return pgcd, u, v
    
    
if __name__ == "__main__" :
    e = euclide_etendu(120 , 23)
    pgcd , u ,v= e.bezout()
    print(f"pgcd: {pgcd} , coef u de bezout: {u} ,  coef u de bezout: {v}")