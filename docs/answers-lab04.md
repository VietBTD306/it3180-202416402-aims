# Câu hỏi thảo luận — Lab 04

## 1. Vì sao chuẩn bị phát hành trên `master` trước chứ không sửa trực tiếp trên nhánh `release/*`?
- Trong **Release Flow**, nhánh `master` là nguồn sự thật duy nhất (single source of truth) và luôn ở trạng thái sẵn sàng phát hành. Việc cập nhật `__version__` và `CHANGELOG.md` trên `master` (qua PR) trước khi cắt `release/lab04` đảm bảo cả `master` và `release/lab04` đều có cùng mốc lịch sử sạch, không bị lệch `CHANGELOG.md` hay metadata phiên bản.
- Nhánh `release/*` sau khi cắt chỉ đóng vai trò **bảo trì ổn định / đóng băng tính năng** (chỉ nhận hotfix nếu thật sự cần), nên tránh thực hiện các thay đổi chuẩn bị phát hành trực tiếp trên đó.

## 2. Vì sao nhánh `release/*` KHÔNG BAO GIỜ được merge ngược vào `master`?
- Nếu merge `release/*` ngược về `master`, các commit **chỉ dành riêng cho dòng phát hành cũ** (ví dụ bump version `1.0.1`, cấu hình triển khai cũ, hoặc changelog của bản vá cũ) sẽ bị kéo ngược vào `master`, gây xung đột version/CHANGELOG với bản đang phát triển (`1.1.0` / `Unreleased`) và làm rối đồ thị lịch sử.
- Thay vào đó, Release Flow dùng **`git cherry-pick -x`** để chỉ lan truyền đúng commit sửa lỗi (hotfix) giữa `master` và `release/*`, giữ hai nhánh độc lập về vòng đời phát hành.

## 3. So sánh Release Flow với GitFlow
| Tiêu chí | Release Flow | GitFlow |
|---|---|---|
| **Số nhánh sống lâu dài** | 1 nhánh chính (`master`); các nhánh `release/*` chỉ sống trong thời gian hỗ trợ phiên bản đó | 2 nhánh sống mãi (`main`/`master` và `develop`) |
| **Nơi tích hợp tính năng mới** | Mọi `feature/*`, `topic/*`, `bugfix/*` merge thẳng vào `master` qua PR | Merge vào `develop`, sau đó mới qua `release/*` sang `main` |
| **Cách đưa hotfix về nhánh chính** | Dùng **`cherry-pick`** (không bao giờ merge `release/*` vào `master`) | Merge ngược `hotfix/*` vào cả `main` và `develop` |
| **Độ phức tạp & tốc độ phát hành** | Đơn giản, đồ thị lịch sử gọn, phù hợp CI/CD & phát hành liên tục | Nặng nề hơn với nhiều tầng merge, dễ phát sinh xung đột kéo dài giữa `main` và `develop` |

## 4. Vì sao phiên bản phát hành này lên `1.0.0` chứ không phải `0.4.0`?
- Theo **Semantic Versioning (SemVer 2.0.0)**:
  - Các phiên bản `0.y.z` (`v0.1.0`, `v0.2.0`, `v0.3.0`) là giai đoạn **phát triển ban đầu (initial development)**, nơi API và cấu trúc có thể thay đổi bất cứ lúc nào và chưa cam kết ổn định cho người dùng cuối.
  - Phiên bản **`1.0.0`** đánh dấu **bản phát hành công khai ổn định đầu tiên (first stable public release)** khi sản phẩm AIMS-mini đã có đầy đủ bộ chức năng cốt lõi (quản lý giỏ hàng, in giỏ hàng, tìm kiếm, tính giảm giá), có bộ unit test tự động đạt chuẩn và cam kết tuân thủ quy tắc tương thích ngược từ mốc này trở đi.
