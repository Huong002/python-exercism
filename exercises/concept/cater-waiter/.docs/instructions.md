# Hướng dẫn

Bạn và các cộng sự điều hành một công ty dịch vụ ăn uống nhỏ.
Bạn vừa đồng ý tổ chức một sự kiện cho một câu lạc bộ nấu ăn địa phương với các món "tủ" của câu lạc bộ.
Câu lạc bộ chưa có kinh nghiệm tổ chức sự kiện lớn, và cần giúp đỡ trong việc sắp xếp, mua sắm, sơ chế và phục vụ.
Bạn quyết định viết vài đoạn script Python nhỏ để tăng tốc toàn bộ quá trình lên kế hoạch.

## 1. Dọn dẹp nguyên liệu món ăn

Các công thức cho sự kiện được thêm vào từ nhiều nguồn khác nhau và nguyên liệu có vẻ bị trùng lặp (_hoặc lặp nhiều lần_) — bạn không muốn mua thừa đồ đâu!
Trước khi bắt đầu mua sắm và nấu nướng, danh sách nguyên liệu của mỗi món cần được "dọn sạch".

Hãy cài đặt hàm `clean_ingredients(<dish_name>, <dish_ingredients>)` nhận vào tên món ăn và một `list` các nguyên liệu.
Hàm này cần trả về một `tuple` gồm tên món ăn ở vị trí đầu tiên, theo sau là một `set` nguyên liệu đã loại bỏ phần tử trùng lặp.


```python
>>> clean_ingredients('Punjabi-Style Chole', ['onions', 'tomatoes', 'ginger paste', 'garlic paste', 'ginger paste', 'vegetable oil', 'bay leaves', 'cloves', 'cardamom', 'cilantro', 'peppercorns', 'cumin powder', 'chickpeas', 'coriander powder', 'red chili powder', 'ground turmeric', 'garam masala', 'chickpeas', 'ginger', 'cilantro'])

>>> ('Punjabi-Style Chole', {'garam masala', 'bay leaves', 'ground turmeric', 'ginger', 'garlic paste', 'peppercorns', 'ginger paste', 'red chili powder', 'cardamom', 'chickpeas', 'cumin powder', 'vegetable oil', 'tomatoes', 'coriander powder', 'onions', 'cilantro', 'cloves'})
```

## 2. Cocktail và mocktail

Sự kiện sẽ có cả cocktail và "mocktail" - đồ uống pha chế _không_ có cồn.
Bạn cần đảm bảo rằng "mocktail" thực sự không chứa cồn và cocktail thực sự _có_ chứa cồn.

Hãy cài đặt hàm `check_drinks(<drink_name>, <drink_ingredients>)` nhận vào tên đồ uống và một `list` các nguyên liệu.
Hàm cần trả về tên đồ uống theo sau là "Mocktail" nếu đồ uống không có nguyên liệu chứa cồn, và tên đồ uống theo sau là "Cocktail" nếu đồ uống có chứa cồn.
Trong phạm vi bài tập này, cocktail chỉ bao gồm các loại đồ uống có cồn từ hằng số ALCOHOLS trong `sets_categories_data.py`:

```python
>>> from sets_categories_data import ALCOHOLS 

>>> check_drinks('Honeydew Cucumber', ['honeydew', 'coconut water', 'mint leaves', 'lime juice', 'salt', 'english cucumber'])
...
'Honeydew Cucumber Mocktail'

>>> check_drinks('Shirley Tonic', ['cinnamon stick', 'scotch', 'whole cloves', 'ginger', 'pomegranate juice', 'sugar', 'club soda'])
...
'Shirley Tonic Cocktail'
```

## 3. Phân loại món ăn

Danh sách khách mời bao gồm những người có nhu cầu ăn uống khác nhau, và nhân viên của bạn sẽ cần phân loại món ăn thành Vegan, Vegetarian, Paleo, Keto, và Omnivore.
Một món ăn chỉ thuộc một nhóm nếu tất cả nguyên liệu của nó đều xuất hiện trong tập nguyên liệu của nhóm đó.

Hãy cài đặt hàm `categorize_dish(<dish_name>, <dish_ingredients>)` nhận vào tên món ăn và một `set` gồm các nguyên liệu của món đó.
Hàm cần trả về một chuỗi (*string*) có dạng `dish name: <CATEGORY>` (_nhóm món ăn mà món đó thuộc về_).
Tất cả các món ăn được cung cấp sẽ "khớp" với một trong các nhóm được import từ `sets_categories_data.py` (VEGAN, VEGETARIAN, PALEO, KETO, hoặc OMNIVORE).

```python
>>> from sets_categories_data import VEGAN, VEGETARIAN, PALEO, KETO, OMNIVORE


>>> categorize_dish('Sticky Lemon Tofu', {'tofu', 'soy sauce', 'salt', 'black pepper', 'cornstarch', 'vegetable oil', 'garlic', 'ginger', 'water', 'vegetable stock', 'lemon juice', 'lemon zest', 'sugar'})
...
'Sticky Lemon Tofu: VEGAN'

>>> categorize_dish('Shrimp Bacon and Crispy Chickpea Tacos with Salsa de Guacamole', {'shrimp', 'bacon', 'avocado', 'chickpeas', 'fresh tortillas', 'sea salt', 'guajillo chile', 'slivered almonds', 'olive oil', 'butter', 'black pepper', 'garlic', 'onion'})
...
'Shrimp Bacon and Crispy Chickpea Tacos with Salsa de Guacamole: OMNIVORE'
```

## 4. Gắn nhãn chất gây dị ứng và thực phẩm hạn chế

Một số khách bị dị ứng và có các hạn chế ăn uống bổ sung.
Những nguyên liệu này cần được gắn thẻ/chú thích cho từng món ăn để không gây ra sự cố.

Hãy cài đặt hàm `tag_special_ingredients(<dish>)` nhận vào một `tuple` gồm tên món ăn ở vị trí đầu tiên, và một `list` hoặc `set` các nguyên liệu của món đó ở vị trí thứ hai.
Trả về tên món ăn theo sau là `set` các nguyên liệu cần lưu ý đặc biệt trong phần mô tả món ăn.
Nguyên liệu bên trong một `list` có thể có hoặc không có phần tử trùng lặp.
Trong phạm vi bài tập này, tất cả các chất gây dị ứng hoặc nguyên liệu đặc biệt cần gắn nhãn đều nằm trong hằng số SPECIAL_INGREDIENTS được import từ `sets_categories_data.py`.

```python
>>> from sets_categories_data import SPECIAL_INGREDIENTS

>>> tag_special_ingredients(('Ginger Glazed Tofu Cutlets', ['tofu', 'soy sauce', 'ginger', 'corn starch', 'garlic', 'brown sugar', 'sesame seeds', 'lemon juice']))
...
('Ginger Glazed Tofu Cutlets', {'garlic','soy sauce','tofu'})

>>> tag_special_ingredients(('Arugula and Roasted Pork Salad', ['pork tenderloin', 'arugula', 'pears', 'blue cheese', 'pine nuts', 'balsamic vinegar', 'onions', 'black pepper']))
...
('Arugula and Roasted Pork Salad', {'pork tenderloin', 'blue cheese', 'pine nuts', 'onions'})
```

## 5. Tổng hợp "danh sách tổng" nguyên liệu

Để chuẩn bị đặt hàng và mua sắm, bạn cần tổng hợp một "danh sách tổng" các nguyên liệu cho mọi món trong thực đơn (_số lượng sẽ điền sau_).

Hãy cài đặt hàm `compile_ingredients(<dishes>)` nhận vào một `list` các món ăn và trả về một `set` gồm tất cả nguyên liệu trong mọi món đã liệt kê.
Mỗi món ăn riêng lẻ được biểu diễn bằng `set` các nguyên liệu của nó.

```python
dishes = [ {'tofu', 'soy sauce', 'ginger', 'corn starch', 'garlic', 'brown sugar', 'sesame seeds', 'lemon juice'},
           {'pork tenderloin', 'arugula', 'pears', 'blue cheese', 'pine nuts',
           'balsamic vinegar', 'onions', 'black pepper'},
           {'honeydew', 'coconut water', 'mint leaves', 'lime juice', 'salt', 'english cucumber'}]

>>> compile_ingredients(dishes)
...
{'arugula', 'brown sugar', 'honeydew', 'coconut water', 'english cucumber', 'balsamic vinegar', 'mint leaves', 'pears', 'pork tenderloin', 'ginger', 'blue cheese', 'soy sauce', 'sesame seeds', 'black pepper', 'garlic', 'lime juice', 'corn starch', 'pine nuts', 'lemon juice', 'onions', 'salt', 'tofu'}
```

## 6. Tách món khai vị để phục vụ trên khay

Chủ nhà đã đưa cho bạn danh sách các món họ muốn sơ chế thành món khai vị "vừa ăn" để phục vụ trên khay.
Bạn cần tách những món này ra khỏi danh sách chính gồm các món được chuẩn bị với khẩu phần lớn hơn.

Hãy cài đặt hàm `separate_appetizers(<dishes>, <appetizers>)` nhận vào một `list` tên món ăn và một `list` tên món khai vị.
Hàm cần trả về `list` tên các món ăn đã loại bỏ tên các món khai vị.
`list` `<dishes>` hoặc `<appetizers>` đều có thể chứa phần tử trùng lặp và có thể cần loại bỏ trùng lặp.

```python
dishes =    ['Avocado Deviled Eggs','Flank Steak with Chimichurri and Asparagus', 'Kingfish Lettuce Cups',
             'Grilled Flank Steak with Caesar Salad','Vegetarian Khoresh Bademjan','Avocado Deviled Eggs',
             'Barley Risotto','Kingfish Lettuce Cups']
          
appetizers = ['Kingfish Lettuce Cups','Avocado Deviled Eggs','Satay Steak Skewers',
              'Dahi Puri with Black Chickpeas','Avocado Deviled Eggs','Asparagus Puffs',
              'Asparagus Puffs']
              
>>> separate_appetizers(dishes, appetizers)
...
['Vegetarian Khoresh Bademjan', 'Barley Risotto', 'Flank Steak with Chimichurri and Asparagus', 
 'Grilled Flank Steak with Caesar Salad']
```

## 7. Tìm nguyên liệu chỉ dùng trong một công thức

Trong từng nhóm (_Vegan, Vegetarian, Paleo, Keto, Omnivore_), bạn sẽ tách ra các nguyên liệu chỉ xuất hiện trong một món ăn duy nhất.
Những nguyên liệu "đơn lẻ" này sẽ được giao cho một người đi mua riêng để đảm bảo không bị bỏ sót khi vội chuẩn bị mọi thứ khác.

Hãy cài đặt hàm `singleton_ingredients(<dishes>, <INTERSECTIONS>)` nhận vào một `list` các món ăn và một hằng số `<CATEGORY>_INTERSECTIONS` tương ứng với cùng nhóm đó.
Mỗi món ăn được biểu diễn bằng một `set` các nguyên liệu của nó.
Mỗi `<CATEGORY>_INTERSECTIONS` là một `set` các nguyên liệu xuất hiện trong nhiều hơn một món ăn trong nhóm.
Sử dụng các phép toán tập hợp, hàm của bạn cần trả về một `set` các nguyên liệu "đơn lẻ" (_các nguyên liệu chỉ xuất hiện trong một món ăn duy nhất trong nhóm_).

```python
from sets_categories_data import example_dishes, EXAMPLE_INTERSECTION

>>> singleton_ingredients(example_dishes, EXAMPLE_INTERSECTION)
...
{'garlic powder', 'sunflower oil', 'mixed herbs', 'cornstarch', 'celeriac', 'honey', 'mushrooms', 'bell pepper', 'rosemary', 'parsley', 'lemon', 'yeast', 'vegetable oil', 'vegetable stock', 'silken tofu', 'tofu', 'cashews', 'lemon zest', 'smoked tofu', 'spaghetti', 'ginger', 'breadcrumbs', 'tomatoes', 'barley malt', 'red pepper flakes', 'oregano', 'red onion', 'fresh basil'}
```
