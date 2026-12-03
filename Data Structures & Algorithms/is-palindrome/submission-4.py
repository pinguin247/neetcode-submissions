class Solution:
    def isPalindrome(self, s: str) -> bool:

        array = list(s)
        left = 0
        right = len(s) -1
        
        print(ord(array[0])) #65 #97
        print(ord('A')) #65 #97

        while left < right:
            if not array[left].isalnum():
                left +=1
                continue
            if not array[right].isalnum():
                right -=1
                continue
            
            if array[left].lower() != array[right].lower():
                return False
            
            left +=1
            right -=1
        
        return True

        