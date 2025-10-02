def prints(n):
    if (n<=0):
        return
    print("codingal")
    prints(n/2)
    prints(n/2)
    ##T(n) = T(n/2) + T(n/2) + O(1) when n>0
    ##t(n) = O(1) when n<=0
    ##the recursure tree for T(n) = T(n/2) + 0(1)