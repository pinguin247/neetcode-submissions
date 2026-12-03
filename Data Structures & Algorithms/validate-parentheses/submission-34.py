class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        #"([{}])"
        # stack = ([{

        hashmap = {
            '(':')',
            '{':'}',
            '[':']',
        }
        
        for c in s:
            if c in hashmap:
                stack.append(c)
            else:
                if not stack:
                    return False
                if stack and hashmap[stack.pop()] != c:
                    return False
        
        if stack:
            return False

        return True
            