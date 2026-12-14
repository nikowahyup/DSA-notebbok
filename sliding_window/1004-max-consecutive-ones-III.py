

def longestOnes(nums : list[int], k : int):

    kiri = 0
    maximum = 0


    for kanan in range(len(nums)):
        if nums[kanan] == 0:
            k -= 1

        if k < 0:
            if nums[kiri] == 0:
                k += 1

            kiri += 1

        panjang = kanan - kiri + 1
        maximum = max(panjang, maximum)

    return maximum





# Example 1
# angka = [1,1,1,0,0,0,1,1,1,1,0]
# print(longestOnes(angka, 2))

 # Example 2
# angka = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1]
# print(longestOnes(angka, 3))

# Example 3
angka = [1,1,1,0,0,0,1,0,1,0,0,1]
print(longestOnes(angka, 2))