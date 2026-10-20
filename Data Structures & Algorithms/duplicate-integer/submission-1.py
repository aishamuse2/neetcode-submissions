class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #create an empty set to rember numbers 
        seen = set()
#visit each number in the loop list 
        for num in nums:
            #check if we already seen this number 
            if num in seen:
                return True
                #rember this number for later 
            
            seen.add(num)
        #all numbers were unique 
        return False
