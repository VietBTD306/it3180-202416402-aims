# Biểu đồ & Đặc tả Use Case — AIMS-mini

## 1. Sơ đồ Use Case

```mermaid
flowchart LR
    Customer((Khách hàng))
    subgraph AIMS["Hệ thống AIMS-mini"]
        UC1["Thêm DVD vào giỏ hàng"]
        UC2["Xóa DVD khỏi giỏ hàng"]
        UC3["Xem giỏ hàng & tổng tiền"]
        UC4["Tìm kiếm DVD theo tiêu đề"]
    end

    Customer --> UC1
    Customer --> UC2
    Customer --> UC3
    Customer --> UC4
```

## 2. Tác nhân (Actors)
- **Khách hàng (Customer):** Người dùng tương tác với giỏ hàng AIMS-mini để quản lý các đĩa DVD muốn mua và tra cứu thông tin đĩa.

## 3. Mô tả các Use Case chính
| Mã UC | Tên Use Case | Luồng chính (Main Flow) |
|---|---|---|
| **UC1** | Thêm DVD vào giỏ hàng (`add_dvd`) | Khách hàng chọn DVD -> Hệ thống kiểm tra giới hạn tối đa (`MAX_NUMBERS_ORDERED = 20`) -> Thêm đĩa vào `Cart` và thông báo thành công (hoặc từ chối nếu đầy). |
| **UC2** | Xóa DVD khỏi giỏ hàng (`remove_dvd`) | Khách hàng chọn DVD cần xóa -> Hệ thống kiểm tra đĩa có trong giỏ -> Xóa đĩa và thông báo thành công (hoặc báo không tìm thấy). |
| **UC3** | Xem giỏ hàng & tổng tiền (`print_cart`, `total_cost`) | Hệ thống kiểm tra giỏ hàng; nếu rỗng in `The cart is empty`, ngược lại liệt kê danh sách DVD kèm tổng chi phí. |
| **UC4** | Tìm kiếm DVD theo tiêu đề (`search_by_title`) | Khách hàng nhập từ khóa tiêu đề -> Hệ thống lọc và trả về danh sách các DVD có tiêu đề khớp từ khóa. |
