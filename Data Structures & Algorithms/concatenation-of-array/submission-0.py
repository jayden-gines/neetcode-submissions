class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        length = len(nums);
        output = [0] * (2*length);
        counter = 0;
        for x in nums:
            output[counter] = x;
            output[counter + len(nums)] = x; 
            counter += 1;

        return output
             
        