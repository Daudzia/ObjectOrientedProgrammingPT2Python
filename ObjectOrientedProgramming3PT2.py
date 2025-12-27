class pair_Elements:
    def twoSum(self, nums, target):
        lookup = {}
        for i , num in enumerate(nums):
            print(lookup)
            if target - num in lookup:
                return(lookup[target-num], i)
            lookup[num] = i
value = int(input("Enter sum for which you want to maj=ke this search: "))
print("index1 = %d, index2 = %d"% pair_Elements().twoSum((10,20,30,40,50,60,70,80,90), value))