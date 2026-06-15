## 1. Cấu trúc cây thư mục (Folder Tree)

```
bai3/
├── core/
│   ├── __init__.py
│   ├── logistics.py
│   └── manager.py
├── utils/
│   ├── __init__.py
│   ├── file_helper.py
│   └── time_helper.py
├── README.md
└── main.py
```

## 2. Phân tích sử dụng import math và from math import \*

Tại sao chúng ta nên hạn chế dùng câu lệnh from math import _ mà nên dùng import math hoặc from math import ceil? Tác hại cụ thể của việc dùng dấu _ là gì?

- **Ô nhiễm không gian tên (Namespace Pollution):** Câu lệnh from math import \* sẽ tự động mang tất cả các hàm và hằng số (chẳng hạn như e, pi, log, pow) đưa thẳng vào không gian tên hiện hành. Bạn có nguy cơ vô tình định nghĩa ra một biến hoặc hàm mới có cùng tên, làm ghi đè đối tượng vốn có từ math, dẫn đến các lỗi khó truy vết.
