<a id="sets"></a>
# Sets

Một [`set`][type-set] là một tập hợp _khả biến (*mutable*)_ và _không có thứ tự_ chứa các đối tượng [_hashable_][hashable].
Các phần tử của `set` phải khác nhau — không cho phép phần tử trùng lặp.
Chúng có thể chứa nhiều kiểu dữ liệu (*data type*) khác nhau và thậm chí cả cấu trúc lồng nhau như một `tuple` của các `tuples` — miễn là mọi phần tử đều có thể _hash_.
Set cũng có một phiên bản bất biến (*immutable*) là [`frozenset`][type-frozenset].

Set thường được dùng nhất để loại bỏ nhanh các phần tử trùng lặp khỏi các cấu trúc dữ liệu hoặc nhóm phần tử khác.
Chúng cũng được dùng để so sánh hiệu quả khi không cần duy trì thứ tự hay theo dõi phần tử trùng lặp.

Giống như các kiểu tập hợp khác (_dictionary, list, tuple_), `sets` hỗ trợ:
- Lặp qua các phần tử bằng `for item in <set>`,
- Kiểm tra phần tử thuộc tập hợp bằng `in` và `not in`,
- Tính độ dài thông qua `len()`, và
- Sao chép nông (*shallow copy*) thông qua `copy()`.

`sets` không hỗ trợ:
- Indexing dưới mọi hình thức
- Sắp xếp thứ tự bằng cách sort hoặc thứ tự chèn
- Slicing
- Nối bằng `+`


Việc kiểm tra phần tử thuộc một `set` có độ phức tạp thời gian hằng số (tính trung bình), so với kiểm tra trong một `list` hoặc `string`, nơi độ phức tạp thời gian tăng lên khi độ dài dữ liệu tăng.
Các method như `<set>.union()`, `<set>.intersection()`, hoặc `<set>.difference()` cũng có độ phức tạp thời gian hằng số (tính trung bình).


<a id="set-construction"></a>
## Khởi tạo Set

Mặc dù set có thể được tạo theo nhiều cách khác nhau, các cách khởi tạo trực tiếp nhất là khai báo _set literal_, dùng constructor của lớp `set` (`set()`), và dùng _set comprehension_.

<a id="set-literals"></a>
### Set Literal

Một `set` có thể được nhập trực tiếp dưới dạng _set literal_ với dấu ngoặc nhọn `{}` và dấu phẩy giữa các phần tử.
Các phần tử trùng lặp sẽ âm thầm bị loại bỏ:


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

Set literal dùng cùng dấu ngoặc nhọn như `dict` literal, nghĩa là bạn cần dùng `set()` để tạo một `set` rỗng.

<a id="the-set-constructor"></a>
### Constructor của Set

`set()` (_constructor của lớp `set`_) có thể được dùng với bất kỳ `iterable` (đối tượng khả lặp) nào được truyền vào làm đối số (*argument*).
Các phần tử của `iterable` được duyệt qua và thêm lần lượt vào `set`.
Thứ tự phần tử không được giữ lại và các phần tử trùng lặp sẽ âm thầm bị loại bỏ:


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

<a id="set-comprehensions"></a>
### Set Comprehension

Giống như `lists` và `dicts`, set có thể được tạo thông qua _comprehension_:

```python
# First, a list with duplicates
>>> numbers = [1,2,3,4,5,6,6,5,4,8,9,9,9,2,3,12,18]

# This set comprehension squares the numbers divisible by 3
# Duplicates are removed.
>>> calculated = {item**2 for item in numbers if item % 3 == 0}
{9, 36, 81, 144, 324}
```

<a id="gotchas-when-creating-sets"></a>
### Những lưu ý dễ gặp khi tạo Set

Do hành vi "unpacking", việc dùng constructor `set` với một chuỗi có thể gây bất ngờ:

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

Hãy nhớ rằng: set có thể chứa nhiều kiểu dữ liệu khác nhau và cả các kiểu dữ liệu _lồng nhau_, nhưng mọi phần tử của `set` đều phải _hashable_:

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

Tuy nhiên, bạn có thể tạo một `set` chứa các `sets` bằng kiểu `frozenset()`:

```python
# Frozensets don't have a literal form.
>>> set_1 = frozenset({'🌈','💦'})
>>> set_2 = frozenset({'☁️','⭐️','🌍'})
>>> set_3 = frozenset({'⛵️', '🚲', '🚀'})

>>> frozen_sets_as_elements = {set_1, set_2, set_3}
>>> frozen_sets_as_elements
{frozenset({'⛵️', '🚀', '🚲'}),
 frozenset({'🌈', '💦'}),
 frozenset({'☁️', '⭐️', '🌍'})}
```


<a id="adding-and-removing-set-members"></a>
## Thêm và xoá phần tử khỏi Set

Bạn có thể thêm hoặc xoá phần tử khỏi một `set` bằng các method `<set>.add(<item>)` và `<set>.remove(<item>)`.
Method `.remove(<item>)` sẽ raise `KeyError` nếu phần tử không có mặt trong `set`:

```python
>>> creatures = {'crow', 'duck', 'fish', 'monkey', 'elephant'}
>>> creatures.add('beaver')
>>> creatures.remove('duck')
>>> creatures
{'beaver', 'crow', 'elephant', 'fish', 'monkey'}

# Trying to remove an item that is not present raises a KeyError
>>> creatures.remove('bear')
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  KeyError: 'bear'
```

<a id="additional-strategies-for-removing-set-members"></a>
### Các cách bổ sung để xoá phần tử khỏi Set

- `<set>.discard(<item>)` sẽ xoá một phần tử khỏi `set`, nhưng sẽ **không** raise `KeyError` nếu phần tử không có mặt.
- `<set>.clear()` sẽ xoá tất cả các phần tử khỏi set.
- `<set>.pop()` sẽ xoá và _trả về_ một phần tử **bất kỳ**, đồng thời raise `KeyError` nếu `set` rỗng.


<a id="set-operations"></a>
## Các phép toán trên Set

Set có các method nhìn chung mô phỏng [các phép toán tập hợp trong toán học][mathematical-sets].
Hầu hết (_không phải tất cả_) các method này đều có [toán tử][operator] tương đương.
Các method thường nhận bất kỳ `iterable` nào làm đối số, trong khi các toán tử yêu cầu cả hai vế của phép toán phải là `set` hoặc `frozenset`.


<a id="membership-testing-between-sets"></a>
### Kiểm tra phần tử chung giữa các Set

Method `<set>.isdisjoint(<other_collection>)` được dùng để kiểm tra xem các phần tử của một `set` có giao nhau với các phần tử của tập hợp khác hay không.
Method này chấp nhận bất kỳ `iterable` hoặc `set` nào làm đối số.
Nó trả về `True` nếu hai set **không có phần tử nào chung**, và `False` nếu có phần tử **chung**.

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

<a id="checking-for-subsets-and-supersets"></a>
### Kiểm tra tập con và tập cha

`<set>.issubset(<other_collection>)` được dùng để kiểm tra xem mọi phần tử trong `<set>` có đồng thời nằm trong `<other_collection>` hay không.
Dạng toán tử là `<set> <= <other_set>`:

```python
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
Nó được dùng để kiểm tra xem mọi phần tử trong `<other_collection>` có đồng thời nằm trong `<set>` hay không.
Dạng toán tử là `<set> >= <other_set>`:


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

<a id="proper-subsets-and-supersets"></a>
### Tập con và tập cha thực sự ('Proper' Subsets and Supersets)

`<set> < <other_set>` và `<set> > <other_set>` được dùng để kiểm tra _tập con thực sự_.
Một `set` là tập con thực sự nếu (`<set> <= <other_set>`) **VÀ** (`<set> != <other_set>`) đối với toán tử `<`.

Một `set` là tập cha thực sự nếu (`<set> >= <other_set>`) **VÀ** (`<set> != <other_set>`) đối với toán tử `>`.
Các toán tử này không có method tương đương:

```python
>>> animal_names = {'albatross','cat','chicken','cow','crow','dog',
                   'eagle','elephant','sparrow','squirrel','tiger'}

>>> animals_also = {'albatross','cat','chicken','cow','crow','dog',
                   'eagle','elephant','sparrow','squirrel','tiger'}

>>> mammals = {'squirrel','dog','cat','cow', 'tiger', 'elephant'}
>>> birds   = {'crow','sparrow','eagle','chicken', 'albatross'}

>>> mammals < animal_names
True

>>> animal_names > birds
True

# A set is not a *proper subset* if set == other set.
>>> animals_also < animal_names
False

# A set is never a *proper subset* of itself
>>> animals_also < animals_also
False
```

<a id="set-unions"></a>
### Hợp các Set

`<set>.union(*<other iterables>)` trả về một `set` mới chứa các phần tử từ `<set>` và tất cả `<other iterables>`.
Dạng toán tử của method này là `<set> | <other set 1> | <other set 2> | ... | <other set n>`.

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

<a id="set-differences"></a>
### Hiệu các Set

`<set>.difference(*<other iterables>)` trả về một `set` mới chứa các phần tử thuộc `<set>` ban đầu nhưng không có trong `<others>`.
Phiên bản toán tử của method này là `<set> - <other set 1> - <other set 2>  -  ... - <other set n>`.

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

<a id="set-intersections"></a>
### Giao các Set

`<set>.intersection(*<other iterables>)` trả về một `set` mới chứa các phần tử chung giữa `set` ban đầu và tất cả `<others>` (nói cách khác, `set` chứa phần mà mọi tập hợp [giao nhau][intersection]).
Phiên bản toán tử của method này là `<set> & <other set> & <other set 2> & ... & <other set n>`.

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

<a id="set-symmetric-differences"></a>
### Hiệu đối xứng các Set

`<set>.symmetric_difference(<other iterable>)` trả về một `set` mới chứa các phần tử nằm trong `<set>` HOẶC `<other>`, nhưng **không nằm trong cả hai**.
Phiên bản toán tử của method này là `<set> ^ <other set>`.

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

Hiệu đối xứng của nhiều hơn hai set sẽ tạo ra một `set` bao gồm cả những phần tử chỉ có ở từng `set` VÀ những phần tử chung giữa nhiều hơn hai set trong chuỗi (_xem chi tiết trong bài viết Wikipedia về [hiệu đối xứng][symmetric_difference]_).

Để chỉ lấy các phần tử riêng biệt của từng `set` trong chuỗi, các phần giao giữa mọi cặp 2 set cần được tổng hợp ở một bước riêng rồi loại bỏ:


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
[mathematical-sets]: https://en.wikipedia.org/wiki/Set_theory#Basic_concepts_and_notation
[operator]: https://www.computerhope.com/jargon/o/operator.htm
[type-frozenset]: https://docs.python.org/3/library/stdtypes.html#frozenset
[type-set]: https://docs.python.org/3/library/stdtypes.html#set
[intersection]: https://www.mathgoodies.com/lessons/sets/intersection
