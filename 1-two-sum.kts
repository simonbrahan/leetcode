class Solution {
  fun twoSum(nums: IntArray, target: Int): IntArray {
    val remainders = nums.indices.associateBy { target - nums[it] }

    for (i in nums.indices) {
      if (remainders.containsKey(nums[i]) && remainders[nums[i]] != i) {
        return intArrayOf(i, remainders[nums[i]]!!)
      }
    }

    throw Exception("No valid answer for input")
  }
}

val s = Solution()

println(s.twoSum(intArrayOf(3, 3), 6).contentToString())
