class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        running_count = 0;
        max_count = 0;
        
        for i in nums:
            if i == 1:
                running_count += 1;
            else:
                running_count = 0;
            if running_count > max_count:
                max_count = running_count;
        
        return max_count;