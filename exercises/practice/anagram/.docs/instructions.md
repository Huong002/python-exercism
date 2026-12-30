# Hướng dẫn

Cho một từ đích và một hoặc nhiều từ ứng viên, nhiệm vụ của bạn là tìm các từ ứng viên là từ đảo chữ (*anagram*) của từ đích.

Từ đảo chữ là cách sắp xếp lại các chữ cái để tạo thành một từ mới: ví dụ `"owns"` là từ đảo chữ của `"snow"`.
Một từ _không phải_ là từ đảo chữ của chính nó: ví dụ, `"stop"` không phải là từ đảo chữ của `"stop"`.

Từ đích và các từ ứng viên được tạo thành từ một hoặc nhiều ký tự chữ cái ASCII (`A`-`Z` và `a`-`z`).
Chữ thường và chữ hoa được coi là tương đương: ví dụ, `"PoTS"` là từ đảo chữ của `"sTOp"`, nhưng `"StoP"` không phải là từ đảo chữ của `"sTOp"`.
Các từ bạn cần tìm phải được lấy từ danh sách từ ứng viên, giữ nguyên cách viết hoa/thường.

Với từ đích `"stone"` và các từ ứng viên `"stone"`, `"tones"`, `"banana"`, `"tons"`, `"notes"`, và `"Seton"`, các từ đảo chữ bạn cần tìm là `"tones"`, `"notes"`, và `"Seton"`.
