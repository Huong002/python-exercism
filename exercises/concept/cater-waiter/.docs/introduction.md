# Sets


Một [`set`][type-set] là một tập hợp khả biến (*mutable*) và _không có thứ tự_ gồm các đối tượng [`hashable`][hashable].
Các phần tử của `set` phải phân biệt — không cho phép phần tử trùng lặp.
`set` có thể chứa nhiều kiểu dữ liệu (*data type*) khác nhau và thậm chí cả cấu trúc lồng nhau như một `tuple` gồm các `tuples` — miễn là mọi phần tử đều `hashable`.
Ngoài ra, `set` còn có phiên bản bất biến (*immutable*) là [`frozensets`][type-frozenset].

`set` thường được dùng nhất để loại bỏ nhanh các phần tử trùng lặp khỏi cấu trúc dữ liệu khác hoặc các nhóm phần tử.
Chúng cũng được dùng để so sánh hiệu quả khi không cần giữ thứ tự hay theo dõi phần tử trùng lặp.

Giống như các kiểu tập hợp khác (_`dict`, `list`, `tuple`_), `sets` hỗ trợ:
- Lặp bằng `for item in <set>`
- Kiểm tra thành viên bằng `in` và `not in`
- Tính độ dài bằng `len()`
- Sao chép nông (*shallow copy*) bằng `copy()`

`sets` không hỗ trợ:
- `indexing` dưới mọi hình thức
- Sắp xếp thứ tự bằng cách sort hoặc chèn phần tử
- `slicing`
- Nối bằng `+`


Việc kiểm tra phần tử có thuộc `set` hay không có độ phức tạp thời gian hằng số (trung bình), so với `list` hoặc `string` nơi độ phức tạp tăng dần theo độ dài dữ liệu.
Các `method` như `<set>.union()`, `<set>.intersection()`, hoặc `<set>.difference()` cũng có độ phức tạp thời gian hằng số (trung bình).


## Literal của `set`

Bạn có thể tạo trực tiếp một `set` dưới dạng _set literal_ bằng cặp dấu ngoặc nhọn `{}` và dấu phẩy giữa các phần tử.
Các phần tử trùng lặp sẽ tự động bị bỏ qua:

```python
>>> one_element = {'➕'}
{'➕'}

>>> multiple_elements = {'➕', '🔻', '🔹', '🔆'}
{'➕', '🔻', '🔹', '🔆'}

>>> multiple_duplicates =  {'Hello!', 'Hello!', 'Hello!', 
                            '¡Hola!','Привіт!', 'こんにちは！', 
                            '¡Hola!','Привіт!', 'こんにちは！'}
{'こんにちは！', '¡Hola!', 'Hello!', 'Привіт!'}
```

Literal của `set` dùng chung dấu ngoặc nhọn với literal của `dict`, nên bạn phải dùng `set()` để tạo một `set` rỗng.


## Hàm tạo `set()`

`set()` (_hàm tạo của lớp `set`_) có thể nhận bất kỳ đối tượng khả lặp (`iterable`) nào làm đối số (*argument*).
Các phần tử của `iterable` sẽ được duyệt qua và thêm từng cái một vào `set`.
Thứ tự phần tử không được giữ nguyên và các phần tử trùng lặp sẽ tự động bị bỏ qua:

```python
# To create an empty set, the constructor must be used.
>>> no_elements = set()
set()

# The tuple is unpacked & each element is added.  
# Duplicates are removed.
>>> elements_from_tuple = set(("Parrot", "Bird", 
                               334782, "Bird", "Parrot"))
{334782, 'Bird', 'Parrot'}

# The list is unpacked & each element is added.
# Duplicates are removed.
>>> elements_from_list = set([2, 3, 2, 3, 3, 3, 5, 
                              7, 11, 7, 11, 13, 13])
{2, 3, 5, 7, 11, 13}
```

### Lưu ý dễ nhầm khi tạo `set`

Do hành vi `unpacking`, việc dùng `set()` với một chuỗi có thể cho kết quả bất ngờ:

```python
# String elements (Unicode code points) are 
# iterated through and added *individually*.
>>> elements_string = set("Timbuktu")
{'T', 'b', 'i', 'k', 'm', 't', 'u'}

# Unicode separators and positioning code points 
# are also added *individually*.
>>> multiple_code_points_string = set('अभ्यास')
{'अ', 'भ', 'य', 'स', 'ा', '्'}
```

`set` có thể chứa nhiều kiểu dữ liệu khác nhau và kiểu dữ liệu _lồng nhau_, nhưng mọi phần tử của `set` đều phải là `hashable`:

```python
# Attempting to use a list for a set member throws a TypeError
>>> lists_as_elements = {['🌈','💦'], 
                        ['☁️','⭐️','🌍'], 
                        ['⛵️', '🚲', '🚀']}

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unhashable type: 'list'


# Standard sets are mutable, so they cannot be hashed.
>>> sets_as_elements = {{'🌈','💦'}, 
                        {'☁️','⭐️','🌍'}, 
                        {'⛵️', '🚲', '🚀'}}

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unhashable type: 'set'
```


## Làm việc với `set`

`set` có các `method` mô phỏng [các phép toán tập hợp trong toán học][mathematical-sets].
Hầu hết (_không phải tất cả_) các `method` này đều có [toán tử][operator] tương ứng.
Các `method` thường nhận bất kỳ `iterable` nào làm đối số, trong khi toán tử yêu cầu cả hai vế của phép toán đều là `sets` hoặc `frozensets`.


### Tập hợp rời nhau (Disjoint Sets)

`method` `<set>.isdisjoint(<other_collection>)` dùng để kiểm tra xem các phần tử của một `sets` có trùng với phần tử nào của `set` khác hay không.
`method` này nhận bất kỳ `iterable` hoặc `set` nào làm đối số.
Nó trả về `True` nếu hai `set` **không có phần tử chung nào**, và `False` nếu có phần tử **chung**.
Không có toán tử tương đương cho thao tác này:


```python
# Both mammals and additional_animals are lists.
>>> mammals = ['squirrel','dog','cat','cow', 'tiger', 'elephant']
>>> additional_animals = ['pangolin', 'panda', 'parrot', 
                          'lemur', 'tiger', 'pangolin']

# Animals is a dict.
>>> animals = {'chicken': 'white',
               'sparrow': 'grey',
               'eagle': 'brown and white',
               'albatross': 'grey and white',
               'crow': 'black',
               'elephant': 'grey', 
               'dog': 'rust',
               'cow': 'black and white',
               'tiger': 'orange and black',
               'cat': 'grey',
               'squirrel': 'black'}
               
# Birds is a set.
>>> birds = {'crow','sparrow','eagle','chicken', 'albatross'}

# Mammals and birds don't share any elements.
>>> birds.isdisjoint(mammals)
True

# There are also no shared elements between 
# additional_animals and birds.
>>> birds.isdisjoint(additional_animals)
True

# Animals and mammals have shared elements.
# **Note** The first object needs to be a set or converted to a set
# since .isdisjoint() is a set method.
>>> set(animals).isdisjoint(mammals)
False
```


### Tập con và tập cha (Subsets and Supersets)

`<set>.issubset(<other_collection>)` dùng để kiểm tra xem mọi phần tử trong `<set>` có đồng thời nằm trong `<other_collection>` hay không.
Dạng toán tử tương ứng là `<set> <= <other_set>`:


```python
# Both mammals and additional_animals are lists.
>>> mammals = ['squirrel','dog','cat','cow', 'tiger', 'elephant']
>>> additional_animals = ['pangolin', 'panda', 'parrot', 
                          'lemur', 'tiger', 'pangolin']

# Animals is a dict.
>>> animals = {'chicken': 'white',
               'sparrow': 'grey',
               'eagle': 'brown and white',
               'albatross': 'grey and white',
               'crow': 'black',
               'elephant': 'grey', 
               'dog': 'rust',
               'cow': 'black and white',
               'tiger': 'orange and black',
               'cat': 'grey',
               'squirrel': 'black'}

# Birds is a set.
>>> birds = {'crow','sparrow','eagle','chicken', 'albatross'}

# Set methods will take any iterable as an argument.
# All members of birds are also members of animals.
>>> birds.issubset(animals)
True

# All members of mammals also appear in animals.
# **Note** The first object needs to be a set or converted to a set
# since .issubset() is a set method.
>>> set(mammals).issubset(animals)
True

# Both objects need to be sets to use a set operator
>>> birds <= set(mammals)
False

# A set is always a loose subset of itself.
>>> set(additional_animals) <= set(additional_animals)
True
```

`<set>.issuperset(<other_collection>)` là phép nghịch đảo của `.issubset()`.
Nó dùng để kiểm tra xem mọi phần tử trong `<other_collection>` có đồng thời nằm trong `<set>` hay không.
Dạng toán tử tương ứng là `<set> >= <other_set>`:


```python
# All members of mammals also appear in animals.
# **Note** The first object needs to be a set or converted to a set
# since .issuperset() is a set method.
>>> set(animals).issuperset(mammals)
True

# All members of animals do not show up as members of birds.
>>> birds.issuperset(animals)
False

# Both objects need to be sets to use a set operator
>>> birds >= set(mammals)
False

# A set is always a loose superset of itself.
>>> set(animals) >= set(animals)
True
```


### Giao của tập hợp (Set Intersections)

`<set>.intersection(*<other iterables>)` trả về một `set` mới chứa các phần tử chung giữa `<set>` gốc và tất cả các `<others>` (_nói cách khác, `set` là nơi mọi tập hợp [giao nhau][intersection]_).
Dạng toán tử của `method` này là `<set> & <other set> & <other set 2> & ... <other set n>`:


```python
>>> perennials = {'Annatto','Asafetida','Asparagus','Azalea',
                 'Winter Savory', 'Broccoli','Curry Leaf','Fennel', 
                 'Kaffir Lime','Kale','Lavender','Mint','Oranges',
                 'Oregano', 'Tarragon', 'Wild Bergamot'}

>>> annuals = {'Corn', 'Zucchini', 'Sweet Peas', 'Marjoram', 
              'Summer Squash', 'Okra','Shallots', 'Basil', 
              'Cilantro', 'Cumin', 'Sunflower', 'Chervil', 
              'Summer Savory'}

>>> herbs = ['Annatto','Asafetida','Basil','Chervil','Cilantro',
            'Curry Leaf','Fennel','Kaffir Lime','Lavender',
            'Marjoram','Mint','Oregano','Summer Savory', 
            'Tarragon','Wild Bergamot','Wild Celery',
            'Winter Savory']


# Methods will take any iterable as an argument.
>>> perennial_herbs = perennials.intersection(herbs)
{'Annatto', 'Asafetida', 'Curry Leaf', 'Fennel', 'Kaffir Lime',
 'Lavender', 'Mint', 'Oregano', 'Wild Bergamot','Winter Savory'}

# Operators require both groups be sets.
>>> annuals & set(herbs)
 {'Basil', 'Chervil', 'Marjoram', 'Cilantro'}
```


### Hợp của tập hợp (Set Unions)

`<set>.union(*<other iterables>)` trả về một `set` mới gồm các phần tử từ `<set>` và tất cả `<other iterables>`.
Dạng toán tử của `method` này là `<set> | <other set 1> | <other set 2> | ... | <other set n>`:


```python
>>> perennials = {'Asparagus', 'Broccoli', 'Sweet Potato', 'Kale'}
>>> annuals = {'Corn', 'Zucchini', 'Sweet Peas', 'Summer Squash'}
>>> more_perennials = ['Radicchio', 'Rhubarb', 
                      'Spinach', 'Watercress']

# Methods will take any iterable as an argument.
>>> perennials.union(more_perennials)
{'Asparagus','Broccoli','Kale','Radicchio','Rhubarb',
'Spinach','Sweet Potato','Watercress'}

# Operators require sets.
>>> set(more_perennials) | perennials
{'Asparagus',
 'Broccoli',
 'Kale',
 'Radicchio',
 'Rhubarb',
 'Spinach',
 'Sweet Potato',
 'Watercress'}
```


### Hiệu của tập hợp (Set Differences)

`<set>.difference(*<other iterables>)` trả về một `set` mới gồm các phần tử có trong `<set>` gốc nhưng không có trong `<others>`.
Dạng toán tử của `method` này là `<set> - <other set 1> - <other set 2> - ...<other set n>`.

```python
>>> berries_and_veggies = {'Asparagus', 
                          'Broccoli', 
                          'Watercress', 
                          'Goji Berries', 
                          'Goose Berries', 
                          'Ramps', 
                          'Walking Onions', 
                          'Blackberries', 
                          'Strawberries', 
                          'Rhubarb', 
                          'Kale', 
                          'Artichokes', 
                          'Currants'}

>>> veggies = ('Asparagus', 'Broccoli', 'Watercress', 'Ramps',
               'Walking Onions', 'Rhubarb', 'Kale', 'Artichokes')

# Methods will take any iterable as an argument.
>>> berries = berries_and_veggies.difference(veggies)
{'Blackberries','Currants','Goji Berries',
 'Goose Berries', 'Strawberries'}

# Operators require sets.
>>> berries_and_veggies - berries
{'Artichokes','Asparagus','Broccoli','Kale',
'Ramps','Rhubarb','Walking Onions','Watercress'}
```


# Hiệu đối xứng của tập hợp (Set Symmetric Difference)

`<set>.symmetric_difference(<other iterable>)` trả về một `set` mới chứa các phần tử nằm trong `<set>` HOẶC `<other>`, **nhưng không nằm trong cả hai**.
Dạng toán tử của `method` này là `<set> ^ <other set>`:


```python
>>> plants_1 = {'🌲','🍈','🌵', '🥑','🌴', '🥭'}
>>> plants_2 = ('🌸','🌴', '🌺', '🌲', '🌻', '🌵')


# Methods will take any iterable as an argument.
>>> fruit_and_flowers = plants_1.symmetric_difference(plants_2)
>>> fruit_and_flowers
{'🌸', '🌺', '🍈', '🥑', '🥭','🌻' }


# Operators require both groups be sets.
>>> fruit_and_flowers ^ plants_1
{'🌲',  '🌸', '🌴', '🌵','🌺', '🌻'}

>>> fruit_and_flowers ^ set(plants_2)
{'🥭', '🌴', '🌵', '🍈', '🌲', '🥑'}
```

~~~~exercism/note

Phép hiệu đối xứng của nhiều hơn hai `set` sẽ tạo ra một `set` bao gồm cả các phần tử chỉ có riêng ở từng `set` VÀ các phần tử xuất hiện chung ở nhiều hơn hai `set` trong dãy (_chi tiết có trong bài viết Wikipedia về [hiệu đối xứng][symmetric_difference]_).

Để chỉ lấy các phần tử chỉ thuộc riêng từng `set` trong dãy, bạn cần gom phần giao giữa mọi cặp 2 `set` ở một bước riêng rồi loại bỏ chúng:


```python
>>> one = {'black pepper','breadcrumbs','celeriac','chickpea flour',
           'flour','lemon','parsley','salt','soy sauce',
           'sunflower oil','water'}

>>> two = {'black pepper','cornstarch','garlic','ginger',
           'lemon juice','lemon zest','salt','soy sauce','sugar',
           'tofu','vegetable oil','vegetable stock','water'}

>>> three = {'black pepper','garlic','lemon juice','mixed herbs',
             'nutritional yeast', 'olive oil','salt','silken tofu',
             'smoked tofu','soy sauce','spaghetti','turmeric'}

>>> four = {'barley malt','bell pepper','cashews','flour',
            'fresh basil','garlic','garlic powder', 'honey',
            'mushrooms','nutritional yeast','olive oil','oregano',
            'red onion', 'red pepper flakes','rosemary','salt',
            'sugar','tomatoes','water','yeast'}

>>> intersections = (one & two | one & three | one & four | 
                     two & three | two & four | three & four)
...
{'black pepper','flour','garlic','lemon juice','nutritional yeast', 
'olive oil','salt','soy sauce', 'sugar','water'}

# The ^ operation will include some of the items in intersections, 
# which means it is not a "clean" symmetric difference - there
# are overlapping members.
>>> (one ^ two ^ three ^ four) & intersections
{'black pepper', 'garlic', 'soy sauce', 'water'}

# Overlapping members need to be removed in a separate step
# when there are more than two sets that need symmetric difference.
>>> (one ^ two ^ three ^ four) - intersections
...
{'barley malt','bell pepper','breadcrumbs', 'cashews','celeriac',
  'chickpea flour','cornstarch','fresh basil', 'garlic powder',
  'ginger','honey','lemon','lemon zest','mixed herbs','mushrooms',
  'oregano','parsley','red onion','red pepper flakes','rosemary',
  'silken tofu','smoked tofu','spaghetti','sunflower oil', 'tofu', 
  'tomatoes','turmeric','vegetable oil','vegetable stock','yeast'}
```

[symmetric_difference]: https://en.wikipedia.org/wiki/Symmetric_difference
~~~~

[hashable]: https://docs.python.org/3.7/glossary.html#term-hashable
[intersection]: https://www.mathgoodies.com/lessons/sets/intersection
[mathematical-sets]: https://en.wikipedia.org/wiki/Set_theory#Basic_concepts_and_notation
[operator]: https://www.computerhope.com/jargon/o/operator.htm
[type-frozenset]: https://docs.python.org/3/library/stdtypes.html#frozenset
[type-set]: https://docs.python.org/3/library/stdtypes.html#set
