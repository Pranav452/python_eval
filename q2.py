result = [x for x in range(1, 1001) if ((x%7==0) ^ (x%9==0)) and str(x)==str(x)[::-1]]
print(result)