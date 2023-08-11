var reduce = function(nums, fn, init) {
  if(!nums.length){
    return init;
  }
  else{
    let sum = init; 
    for(let value of nums){
      console.log(value)
      sum = fn(sum,value);
    }
   return sum; 
  }
};