def palindrom_bulma(s):
    n = len(s)
    s_ters = s[::-1]
    
    
    dp = [] 
    for i in range(n + 1):
        satir = []
        for j in range(n + 1):
            satir.append(0)
        dp.append(satir)

  
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if s[i - 1] == s_ters[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                if dp[i - 1][j] > dp[i][j - 1]:
                    dp[i][j] = dp[i - 1][j]
                else:
                    dp[i][j] = dp[i][j - 1]

    
    bulunan_harfler = [] 
    i = n
    j = n
    while i > 0 and j > 0:
        if s[i - 1] == s_ters[j - 1]:
            bulunan_harfler.append(s[i - 1]) 
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
            
    return "".join(bulunan_harfler)

