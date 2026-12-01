from math import ceil, floor, inf
import unittest


def valOrDefault(l: list, idx: int, defaultVal):
    if idx < 0:
        return defaultVal

    try:
        return l[idx]
    except IndexError:
        return defaultVal


class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        short, long = sorted([nums1, nums2], key=lambda nums: len(nums))
        short_len = len(short)
        long_len = len(long)
        total_len = short_len + long_len
        total_len_is_even = total_len % 2 == 0
        total_split_len = ceil(total_len / 2)
        short_split_left = 0
        short_split_right = short_len

        while True:
            short_split_len = short_split_left + floor(
                (short_split_right - short_split_left) / 2
            )

            long_split_len = total_split_len - short_split_len

            short_left_end_val = valOrDefault(short, short_split_len - 1, -inf)
            long_left_end_val = valOrDefault(long, long_split_len - 1, -inf)
            short_right_start_val = valOrDefault(short, short_split_len, inf)
            long_right_start_val = valOrDefault(long, long_split_len, inf)

            if short_left_end_val > long_right_start_val:
                short_split_right = short_split_len - 1
                continue

            if long_left_end_val > short_right_start_val:
                short_split_left = short_split_len + 1
                continue

            highest_left_val = max(short_left_end_val, long_left_end_val)

            if total_len_is_even:
                lowest_right_val = min(short_right_start_val, long_right_start_val)
                return (highest_left_val + lowest_right_val) / 2

            return highest_left_val


class helperTests(unittest.TestCase):
    def test_val_or_default(self):
        l = [1, 2, 3]
        default = inf
        self.assertEqual(inf, valOrDefault(l, -1, inf))
        self.assertEqual(1, valOrDefault(l, 0, inf))
        self.assertEqual(2, valOrDefault(l, 1, inf))
        self.assertEqual(3, valOrDefault(l, 2, inf))
        self.assertEqual(inf, valOrDefault(l, 3, inf))


class SolutionTests(unittest.TestCase):
    def test_samples(self):
        tests = [
            [[1, 3], [2], 2],
            [[1, 2], [3, 4], 2.5],
            [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17], 9],
        ]

        s = Solution()

        for l1, l2, expect in tests:
            self.assertEqual(
                expect,
                s.findMedianSortedArrays(l1, l2),
                f"Failed with {l1}, {l2}",
            )


if __name__ == "__main__":
    unittest.main()
