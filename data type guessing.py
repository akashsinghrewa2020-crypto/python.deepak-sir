import math

n, k, a = map(int, input().split())

INT_MAX = 2147483647
LL_MAX = 9223372036854775807

# log of limits
log_int = math.log(INT_MAX)
log_ll = math.log(LL_MAX)

# handle k == 1 separately (to avoid log(1)=0)
if k == 1:
    log_res = math.log(n)
else:
    log_res = math.log(n) + a * math.log(k)

if log_res <= log_int:
    print("int")
elif log_res <= log_ll:
    print("long long")
else:
    print("double")
