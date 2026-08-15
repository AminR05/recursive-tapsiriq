# from functools import reduce

# # # Lambda ilə factorial hesablayan recursive function hazırlayın.
# factorial=lambda n:1 if <= else n *factorial(n-1)
# print(factorial(5))

# factorial = reduce(lambda x, y: x * y, range(1, n + 1), 1)

# from functools import reduce

# n = 5
# if n < 0:
#     print("Factorial not defined for negative numbers")

# factorial = reduce(lambda x, y: x * y, range(1, n + 1), 1)

# print(f'Factorial of {n} is {factorial}')

# Output:
# Factorial of 5 is 120
# ---------------------------------------------------------------------------------------

# Dictionary datalarını düzləşdirən bir recursive funksiya hazırlayın. Örnək:
# letdict = {'a': 1, 'v': {'b': 2}, 'c': {'f': 3, 'c': 3, 'h': {'r': 5}, 'p': 3}, 'y': 9} 
# output: {'a': 1, 'b': 2, 'f': 3, 'c': 3, 'r': 5, 'p': 3, 'y': 9}                 [YAZA BILMEDIM]





# Aşağıdakı ədədlər arasında rəqəmlərinin cəmi ən yüksək olanı çıxarın.
# numbers=[85856, 73930, 95298, 57870, 99688, 92907, 13075, 12905, 52948, 97687, 10832, 78757, 99502, 65889, 34618, 59109, 83419, 31486, 94522, 34400]


# def get_digits_sum(number):
#     digits=map(lambda x:int (x), str(number))
#     return sum(digits)

# max_value=max(numbers,key=get_digits_sum)       [SET VIDEOSUNA BAXIB YAZDIM]
# min_value=min(numbers,key=get_digits_sum)
# print(max_value)
# print(min_value)
# ---------------------------------------------------------------------------------------------------
# Şaxta baba uşaqlara hədiyyələr paylayır, ancaq bu təsadüfi şəkildə olduğu üçün bəzi ədalətsizliklər yaranır və uşaqlar 
# şikayət üçün list hazırlamaq istəyirlər. Bu listi hazırlamaq üçün sizə müraciət edib, bahadan ucuza kimə hansı 
# hədiyyəni və hansı qiymətə olduğunu yazmağınızı istəyiblər. Hədiyyələr və uşaqların adlarının indeksləri eynidir. 
# Datalardan istifadə edərək məlumatı hazırlayın.


# children = ['Arif', 'Babek', 'Hesen', 'Rufet', 'Sahin', 'Eldeniz', 'Turan', 'Sahmar', 'Kamal', 'Ruslan']
# gifts = ['Ball', 'Iphone', 'Bicycle', 'Ball', 'Piano', 'Bicycle', 'Socks', 'Play Station', 'Ball', 'Socks']
# prices = {'Ball': 10, 'Iphone': 1100, 'Bicycle': 500, 'Piano': 1500, 'Socks': 10, 'Play Station': 1200}

# children_gifts=zip(children,gifts)

# sorted_children_gifts=sorted(children_gifts,key=lambda x:prices.get(x[1]),reverse=True)

# # print(sorted_children_gifts)

# for child,gift in sorted_children_gifts:
#     print('{} {} manat dəyərində {} götürüb'.format(child,prices[gift],gift))        [SET VIDEOSUNA BAXIB YAZDIM]
# ---------------------------------------------------------------------------------------------------
# Aşağıdakı dataları tiplərinə görə sıralamaq lazımdır. Sıra bu şəkildə olacaq: Listlər, Dictionarylər, Booleanlar, İntegerlər, Floatlar, Stringlər.

# types=[list,dict,bool,int,float,str]

# data=[{'a': 1, 'b': 2}, 5, 7.8, 'asdf', 23, ['a', 'b'], True,  False]                [SET VIDEOSUNA BAXIB YAZDIM]

# data_sorted=sorted(data, key=lambda el: types.index(type(el)))

# print(data_sorted)