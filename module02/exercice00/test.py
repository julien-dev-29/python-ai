from jr_map import jr_map
from jr_filter import jr_filter
from jr_reduce import jr_reduce

x = [1, 2, 3, 4, 5]

# 1. ft_map
res_map = jr_map(lambda dum: dum + 1, x)
print(res_map)        # <generator object ft_map.<locals>.<genexpr> at ...>
print(list(res_map))  # [2, 3, 4, 5, 6]

# 2. ft_filter
res_filter = jr_filter(lambda dum: not (dum % 2), x)
print(res_filter)        # <generator object ft_filter.<locals>.<genexpr> at ...>
print(list(res_filter))  # [2, 4]

# 3. ft_reduce
lst = ['H', 'e', 'l', 'l', 'o', ' ', 'w', 'o', 'r', 'l', 'd']
res_reduce = jr_reduce(lambda u, v: u + v, lst)
print(res_reduce)  # 'Hello world'
