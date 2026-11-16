use std::collections::HashMap;
impl Solution {
    pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32> {
        let mut hash :HashMap<i32,i32> = HashMap::new();
        for i in 0..nums.len(){
            let complement :i32= target - nums[i];
            if hash.contains_key(&complement) {
               return vec![hash[&complement],i as i32];
            }
            hash.insert(nums[i],i as i32);
        }
        vec![]
    }
}