class Solution:
    def findMedian(self, arr):
        #code here.
        arr.sort()
        
        median = 0
        
        total = len(arr)
        
        if total % 2 != 0:    
            for i in range(0, (len(arr)//2)+1):
                
                median = arr[i]
        else:
            for i in range(0, (len(arr)//2)+1):
                
                median = (arr[i] + arr[i-1])/2
        
        return median
        
        