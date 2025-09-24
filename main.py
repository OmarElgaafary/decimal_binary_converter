def binary_to_decimal(bits):
    res = 0
    end = len(bits) - 1

    for bit in bits:
        res +=  int(bit) * (2 ** end)
        end -= 1
    
    return res


def decimal_to_binary(num):
    res = ""
    current = num
    
    while (current != 0):
        remainder = current % 2
        res += str(remainder)

        current = current // 2

    return res[::-1]


# test
print(decimal_to_binary(52673) == "1100110111000001")
print(binary_to_decimal("1100110111000001") == 52673)