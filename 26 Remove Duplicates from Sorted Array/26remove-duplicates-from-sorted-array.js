/**
 * @param {number[]} nums
 * @return {number}
 */
var removeDuplicates = function(nums) {
    let counter = 0;
    for (let i = 0; i < nums.length; i++) {
        while(nums[i] == nums[i-1]){
            counter++;
            nums.splice(i,1)
        }
    }
};
