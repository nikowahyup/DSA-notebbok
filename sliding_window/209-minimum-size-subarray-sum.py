
class Solution:
    def MinSize(self, nums : list, target : int) -> int:
        kiri = 0
        total = 0
        min_panjang = float('inf')

        for kanan in range(len(nums)):
            total += nums[kanan]

            while total >= target:
                panjang = kanan - kiri + 1
                min_panjang = min(min_panjang, panjang)
                total -= nums[kiri]
                kiri += 1

        return 0 if min_panjang == float('inf') else min_panjang


