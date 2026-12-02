class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #prefix
        prefix = []
        prefix.append(1)
        postfix = []
        postfix.append(1)

        # [1,1,2,8]
        # [48,24,6,1]

        for i in range(len(nums) - 1):
            prefix.append(prefix[i]*nums[i])

        reversenum = nums[::-1]

        for i in range(len(reversenum) - 1):
            postfix.append(postfix[i]*reversenum[i])

        postfix = postfix[::-1]

        result = [postfix[i] *prefix[i]  for  i in range(len(nums))]
        
        return result


            

            
