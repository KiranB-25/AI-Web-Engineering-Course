# *args

def cal_sum(*nums):
    return sum(nums)

print(cal_sum(2, 4, 4))


def cal_sum(*nums):
    total = 0

    for num in nums:
        total +=num
    return total

print(cal_sum(5, 5, 5))