def bracket_combinations(num: int) -> int:
    if num < 0:
        return 0

    dp = [0] * (num + 1)

    dp[0] = 1

    for i in range(1, num + 1):
        for j in range(i):
            dp[i] += dp[j] * dp[i - 1 - j]

    return dp[num]


try:
    input_number = int(input("Enter a positive number: "))
    print(bracket_combinations(input_number))
except (ValueError, EOFError):
    print("Please enter a integer!")