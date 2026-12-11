def rob(houses: list[int]) -> int:
    two_houses_ago = 0
    previous_house = 0

    for amount in houses:
        current = max(previous_house, two_houses_ago + amount)
        two_houses_ago = previous_house
        previous_house = current

    return previous_house


def length_of_lis(nums: list[int]) -> int:
    if not nums:
        return 0

    dp = [1] * len(nums)

    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)


def edit_distance(source: str, target: str) -> int:
    rows = len(source) + 1
    columns = len(target) + 1
    dp = [[0] * columns for _ in range(rows)]

    for i in range(rows):
        dp[i][0] = i
    for j in range(columns):
        dp[0][j] = j

    for i in range(1, rows):
        for j in range(1, columns):
            if source[i - 1] == target[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],
                    dp[i][j - 1],
                    dp[i - 1][j - 1],
                )

    return dp[-1][-1]