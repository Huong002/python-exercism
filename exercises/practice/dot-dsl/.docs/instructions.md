# Hướng dẫn

Một [Ngôn ngữ chuyên biệt miền (Domain Specific Language - DSL)][dsl] là một ngôn ngữ nhỏ được tối ưu cho một lĩnh vực cụ thể.
Vì có tính chuyên biệt, DSL có thể cải thiện đáng kể năng suất và mức độ dễ hiểu bằng cách cho phép người viết khai báo _cái gì_ họ muốn thay vì _như thế nào_.

Một lĩnh vực bài toán mà DSL thường được áp dụng là các tuỳ chỉnh và cấu hình phức tạp.

Ví dụ, [ngôn ngữ DOT][dot-language] cho phép bạn viết mô tả dạng văn bản của một đồ thị, sau đó được một trong các công cụ [Graphviz][graphviz] (như `dot`) chuyển thành hình ảnh.
Một đồ thị đơn giản trông như sau:

    graph {
        graph [bgcolor="yellow"]
        a [color="red"]
        b [color="blue"]
        a -- b [color="green"]
    }

Đặt nội dung này vào tệp `example.dot` và chạy `dot example.dot -T png -o example.png` sẽ tạo ra hình ảnh `example.png` gồm một hình tròn đỏ và một hình tròn xanh dương nối với nhau bằng một đường màu xanh lá trên nền vàng.

Hãy viết một Ngôn ngữ chuyên biệt miền tương tự ngôn ngữ dot của Graphviz.

DSL của chúng ta tương tự ngôn ngữ dot của Graphviz ở chỗ nó sẽ được dùng để tạo các cấu trúc dữ liệu đồ thị.
Tuy nhiên, khác với ngôn ngữ DOT, DSL của chúng ta sẽ là một DSL nội bộ chỉ dùng trong ngôn ngữ của chúng ta.

[Tìm hiểu thêm về sự khác biệt giữa DSL nội bộ và DSL bên ngoài][fowler-dsl].

[dsl]: https://en.wikipedia.org/wiki/Domain-specific_language
[dot-language]: https://en.wikipedia.org/wiki/DOT_(graph_description_language)
[graphviz]: https://graphviz.org/
[fowler-dsl]: https://martinfowler.com/bliki/DomainSpecificLanguage.html
