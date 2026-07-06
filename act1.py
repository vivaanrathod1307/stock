prices = [100,180,260,40,310,535,696]
profit = 0
for i in range(1,len(prices)):
    if prices[i] > prices[i - 1]:
        profit += prices[i] - prices[i - 1]
print("stock prices:",prices)
print("maximum profit:",profit)


heights = [1,2,3,4,5,6,7,8,7,6,5,4,3,2,1]
n = len (heights)
lefttallest= [0] * n
lefttallest [0] = heights[0]
for i in range(1,n):
    lefttallest[i] = max 