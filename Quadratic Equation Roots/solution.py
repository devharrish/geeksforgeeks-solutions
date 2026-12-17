class Solution:
    def quadraticRoots(self, a, b, c):
        
        d = (b*b) - 4*a*c
        
        result = []
        
        if d < 0:
            return [-1]
        else:
            r1 = math.floor(-b + (d ** 0.5)) // (2*a)
            r2 = math.floor(-b - (d ** 0.5)) // (2*a)
            if r1 > r2:
                result.append(r1)
                result.append(r2)
                return result
            else:
                result.append(r2)
                result.append(r1)
                return result
                
        