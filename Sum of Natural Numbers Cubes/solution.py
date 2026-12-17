class Solution:
    def sumOfSeries(self, n: int) -> int:
        
        cube = 0
        
        for i in range(1, n+1):
            
            cube += i ** 3
            
        
        return cube
            