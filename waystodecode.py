def numDecodings(s):
    if not s or s[0] == "0": return 0
    dp = [1, 1]
    for i in range(1, len(s)):
        if s[i] == "0":
            if s[i-1] in ["1", "2"]:
                dp.append(dp[-2])
            else:
                return 0
        elif 10 <= int(s[i-1:i+1]) <= 26:
            dp.append(dp[-1] + dp[-2])
        else:
            dp.append(dp[-1])
    return dp[-1]
