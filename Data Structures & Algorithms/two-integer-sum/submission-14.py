class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #create a hashmap
        seen = {}
        for index in range(len(nums)) : # running through the whole nums array 
            seen[nums[index]] = index # adding each number to the mapas the key, with the index as the value

        #hashmap created, now we're checking the array against the hashmap keys to find our matching number
        # 1. we look at a number in the array (currentArrayNum)
        # 2. we figure out what number could be added to our currentArrayNum to hit our target (missingNum)
        # 3. we look if missingNum is in our dictionary and it's not at the same index as our currentArrayNum
        # y4. if step 3 passes, we return the indexes of currentArrayNum and the missingNum

        for index, currentArrayNum in enumerate(nums) :
            missingNum = target - currentArrayNum
            if missingNum in seen and seen[missingNum] != index :
                return [index, seen[missingNum]] 