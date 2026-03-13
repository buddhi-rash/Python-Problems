def fast_exp(base, exponent, mod):
    if exponent == 0:
        return 1
    elif exponent % 2 == 0:
        result = fast_exp(base, exponent // 2, mod)
        return result * result % 2
    else:
        result = fast_exp(base, exponent -1, mod)
        return base * result % mod
    