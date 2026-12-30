# Hướng dẫn

Mecha Munch™, một công ty tự động hoá việc mua sắm tạp hoá, vừa tuyển bạn vào làm ứng dụng đặt hàng của họ.
Nhóm của bạn được giao nhiệm vụ xây dựng một MVP (_[sản phẩm khả dụng tối thiểu][mvp]_) để quản lý tất cả các thao tác giỏ hàng cơ bản, cho phép người dùng thêm, xoá và sắp xếp các món đồ cần mua.
May mắn là một nhóm khác sẽ lo toàn bộ phần tiền nong và thanh toán!

## 1. Thêm mặt hàng vào giỏ hàng của người dùng

MVP cần cho phép người dùng thêm mặt hàng vào giỏ hàng.
Đó có thể là một mặt hàng đơn lẻ hoặc nhiều mặt hàng cùng lúc.
Vì đây là MVP, số lượng mặt hàng được biểu thị bằng cách _lặp lại_.
Nếu người dùng muốn thêm 2 quả cam ('Oranges'), chuỗi 'Oranges' sẽ xuất hiện hai lần trong đối tượng khả lặp (*iterable*) đầu vào.
Nếu người dùng đã có mặt hàng đó trong giỏ, số lượng trong giỏ cần được tăng thêm 1.
Nếu mặt hàng đó _mới_ so với giỏ hàng, nó cần được thêm vào với số lượng là 1.

Hãy tạo hàm `add_item(<current_cart>, <items_to_add>)` nhận vào một dictionary giỏ hàng và bất kỳ đối tượng khả lặp dạng list nào chứa các mặt hàng cần thêm làm đối số (*argument*).
Hàm cần trả về một dictionary giỏ hàng mới hoặc đã được cập nhật cho người dùng.

```python
>>> add_item({'Banana': 3, 'Apple': 2, 'Orange': 1},
              ('Apple', 'Apple', 'Orange', 'Apple', 'Banana'))
{'Banana': 4, 'Apple': 5, 'Orange': 2}

>>> add_item({'Banana': 3, 'Apple': 2, 'Orange': 1},
              ['Banana', 'Orange', 'Blueberries', 'Banana'])
{'Banana': 5, 'Apple': 2, 'Orange': 2, 'Blueberries': 1}
```

## 2. Đọc các mặt hàng từ ứng dụng ghi chú của người dùng

Ôi không.
Có vẻ nhóm sản phẩm đang bị [trượt phạm vi tính năng][feature creep].
Họ muốn thêm chức năng bổ sung cho MVP.
Giờ đây ứng dụng phải tạo ra một giỏ hàng bằng cách đọc các mặt hàng từ ứng dụng ghi chú của người dùng.
Tiện lợi cho người dùng, nhưng hơi tốn thêm công cho đội ngũ.

Hãy tạo hàm `read_notes(<notes>)` có thể nhận bất kỳ đối tượng khả lặp dạng list nào làm đối số.
Hàm cần phân tích các mặt hàng và tạo ra một giỏ hàng/dictionary cho người dùng.
Mỗi mặt hàng cần được thêm vào với số lượng là 1.
Sau đó trả về giỏ hàng mới của người dùng.

```python
>>> read_notes(('Banana','Apple', 'Orange'))
{'Banana': 1, 'Apple': 1, 'Orange': 1}

>>> read_notes(['Blueberries', 'Pear', 'Orange', 'Banana', 'Apple'])
{'Blueberries' : 1, 'Pear' : 1, 'Orange' : 1, 'Banana' : 1, 'Apple' : 1}
```

## 3. Cập nhật mục "Ý tưởng" công thức nấu ăn

Ứng dụng có một mục "ideas" (ý tưởng) chứa đầy các công thức hoàn chỉnh từ nhiều nền ẩm thực khác nhau.
Người dùng có thể chọn bất kỳ công thức nào trong số đó và tự động thêm tất cả nguyên liệu của nó vào giỏ hàng.
Quản lý dự án yêu cầu bạn tạo một cách để chỉnh sửa các công thức "ideas" này, vì nhóm nội dung cứ liên tục thay đổi nguyên liệu và số lượng.

Hãy tạo hàm `update_recipes(<ideas>, <recipe_updates>)` nhận vào một dictionary "ideas" và một đối tượng khả lặp chứa các bản cập nhật công thức làm đối số.
Hàm cần trả về dictionary "ideas" mới hoặc đã được cập nhật.

```python
>>>update_recipes(
    {'Banana Bread' : {'Banana': 1, 'Apple': 1, 'Walnuts': 1, 'Flour': 1, 'Eggs': 2, 'Butter': 1},
     'Raspberry Pie' : {'Raspberry': 1, 'Orange': 1, 'Pie Crust': 1, 'Cream Custard': 1}},
    (('Banana Bread', {'Banana': 4,  'Walnuts': 2, 'Flour': 1, 'Butter': 1, 'Milk': 2, 'Eggs': 3}),)
    )
...

{'Banana Bread': {'Banana': 4, 'Walnuts': 2, 'Flour': 1, 'Butter': 1, 'Milk': 2, 'Eggs': 3}, 
 'Raspberry Pie': {'Raspberry': 1, 'Orange': 1, 'Pie Crust': 1, 'Cream Custard': 1}}

>>> update_recipes(
    {'Banana Bread' : {'Banana': 1, 'Apple': 1, 'Walnuts': 1, 'Flour': 1, 'Eggs': 2, 'Butter': 1},
    'Raspberry Pie' : {'Raspberry': 1, 'Orange': 1, 'Pie Crust': 1, 'Cream Custard': 1},
    'Pasta Primavera': {'Eggs': 1, 'Carrots': 1, 'Spinach': 2, 'Tomatoes': 3, 'Parmesan': 2, 'Milk': 1, 'Onion': 1}},
    [('Raspberry Pie', {'Raspberry': 3, 'Orange': 1, 'Pie Crust': 1, 'Cream Custard': 1, 'Whipped Cream': 2}),
    ('Pasta Primavera', {'Eggs': 1, 'Mixed Veggies': 2, 'Parmesan': 2, 'Milk': 1, 'Spinach': 1, 'Bread Crumbs': 1}),
    ('Blueberry Crumble', {'Blueberries': 2, 'Whipped Creme': 2, 'Granola Topping': 2, 'Yogurt': 3})]
    )
...

{'Banana Bread': {'Banana': 1, 'Apple': 1, 'Walnuts': 1, 'Flour': 1, 'Eggs': 2, 'Butter': 1}, 
 'Raspberry Pie': {'Raspberry': 3, 'Orange': 1, 'Pie Crust': 1, 'Cream Custard': 1, 'Whipped Cream': 2}, 
 'Pasta Primavera': {'Eggs': 1, 'Mixed Veggies': 2, 'Parmesan': 2, 'Milk': 1, 'Spinach': 1, 'Bread Crumbs': 1},
 'Blueberry Crumble': {'Blueberries': 2, 'Whipped Creme': 2, 'Granola Topping': 2, 'Yogurt': 3}}
```

## 4. Sắp xếp các mặt hàng trong giỏ hàng của người dùng

Khi người dùng đã có giỏ hàng, ứng dụng cho phép họ sắp xếp các mặt hàng theo thứ tự bảng chữ cái.
Điều này giúp tìm đồ dễ hơn, và hỗ trợ phát hiện các lỗi nhập liệu như có cả 'potatoes' và 'Potato' trong cơ sở dữ liệu.

Hãy tạo hàm `sort_entries(<cart>)` nhận vào một giỏ hàng/dictionary làm đối số và trả về một giỏ hàng mới đã được sắp xếp theo thứ tự bảng chữ cái.

```python
>>> sort_entries({'Banana': 3, 'Apple': 2, 'Orange': 1})
{'Apple': 2, 'Banana':3, 'Orange': 1}
```

## 5. Gửi giỏ hàng của người dùng đến cửa hàng để xử lý đơn

Ứng dụng cần gửi giỏ hàng của một người dùng đến cửa hàng để xử lý đơn hàng.
Tuy nhiên, nhân viên mua hộ tại cửa hàng cần biết mặt hàng nằm ở dãy kệ nào và có cần bảo quản lạnh hay không.
Vì vậy (_khá tuỳ tiện_), "giỏ hàng xử lý đơn" (*fulfillment cart*) cần được sắp xếp theo thứ tự bảng chữ cái ngược lại, với số lượng mặt hàng kết hợp cùng thông tin vị trí và bảo quản lạnh.

Hãy tạo hàm `send_to_store(<cart>, <aisle_mapping>)` nhận vào giỏ hàng của người dùng và một dictionary chứa số dãy kệ cùng giá trị `True`/`False` cho biết mặt hàng có cần bảo quản lạnh hay không.
Hàm cần `return` một "giỏ hàng xử lý đơn" kết hợp gồm (số lượng, dãy kệ và bảo quản lạnh) cho từng mặt hàng khách đang đặt.
Các mặt hàng phải xuất hiện theo thứ tự bảng chữ cái _ngược lại_.

```python
>>> send_to_store({'Banana': 3, 'Apple': 2, 'Orange': 1, 'Milk': 2},
                  {'Banana': ['Aisle 5', False], 'Apple': ['Aisle 4', False], 'Orange': ['Aisle 4', False], 'Milk': ['Aisle 2', True]})
{'Orange': [1, 'Aisle 4', False], 'Milk': [2, 'Aisle 2', True], 'Banana': [3, 'Aisle 5', False], 'Apple': [2, 'Aisle 4', False]}
```

## 6. Cập nhật tồn kho cửa hàng theo đơn hàng người dùng đã đặt

Ứng dụng không thể cứ nhận đơn đặt hàng mãi được.
Cuối cùng thì cửa hàng cũng sẽ hết nhiều loại sản phẩm.
Vì vậy bản MVP ứng dụng của bạn cần cập nhật tồn kho cửa hàng mỗi khi người dùng gửi đơn hàng đến cửa hàng.
Nếu không, khách hàng sẽ đặt phải những sản phẩm thực tế đã hết.

Hãy tạo hàm `update_store_inventory(<fulfillment_cart>, <store_inventory>)` nhận vào một "giỏ hàng xử lý đơn" và một tồn kho cửa hàng.
Hàm cần trừ số lượng tồn kho cửa hàng đi số lượng "đã đặt" trong "giỏ hàng xử lý đơn", rồi trả về tồn kho cửa hàng đã được cập nhật.
Khi số lượng của một mặt hàng trong cửa hàng giảm xuống 0, số lượng đó cần được thay bằng thông báo 'Out of Stock'.

```python
>>> update_store_inventory({'Orange': [1, 'Aisle 4', False], 'Milk': [2, 'Aisle 2', True], 'Banana': [3, 'Aisle 5', False], 'Apple': [2, 'Aisle 4', False]},
{'Banana': [15, 'Aisle 5', False], 'Apple': [12, 'Aisle 4', False], 'Orange': [1, 'Aisle 4', False], 'Milk': [4, 'Aisle 2', True]})

{'Banana': [12, 'Aisle 5', False], 'Apple': [10, 'Aisle 4', False], 'Orange': ['Out of Stock', 'Aisle 4', False], 'Milk': [2, 'Aisle 2', True]}
```

[feature creep]: https://en.wikipedia.org/wiki/Feature_creep
[mvp]: https://en.wikipedia.org/wiki/Minimum_viable_product
