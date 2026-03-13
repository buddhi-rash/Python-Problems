#time complexity 126ms (83.13%)
#space complexity 17.01mb (8.11%)

class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        flowerbed = [0] + flowerbed + [0]
        count, i = 0, 1

        while i < len(flowerbed) - 1:
            if flowerbed[i - 1] == flowerbed[i] == flowerbed[i + 1] == 0:
                count += 1
                flowerbed[i] == 1
                i += 2


            else:
                i += 1

        return True if count >= n else False


#time complexity 137ms (27.52.97%)
#space complexity 16.86mb (54.75%)

class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:

        for i in range(len(flowerbed)):
            left = i == 0 or flowerbed[i - 1] == 0
            right = i == len(flowerbed) - 1 or flowerbed[i + 1] == 0

            if left and right and flowerbed[i] == 0:
                flowerbed[i] = 1
                n -= 1

        return n <= 0

















