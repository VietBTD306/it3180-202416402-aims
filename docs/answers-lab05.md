# Câu hỏi thảo luận — Lab 05

## 1. Vì sao ở Phần A chưa gắn tag `v1.1.0` ngay khi vừa cắt nhánh `release/lab05`?
- **Tag phát hành (`v1.1.0`) là một baseline bất biến (immutable release artifact)** đánh dấu thời điểm sản phẩm thực sự sẵn sàng bàn giao cho người dùng. Khi vừa cắt nhánh `release/lab05`, phiên bản `1.1.0` mới bước vào giai đoạn **ổn định / kiểm thử tiền phát hành (stabilization / release candidate)** và vẫn có thể cần nhận các bản vá khẩn cấp (như hotfix `search_by_title` ở Phần E).
- Nếu gắn tag `v1.1.0` quá sớm rồi mới phát hiện lỗi, ta không thể (và không được phép) dời tag đã công bố mà buộc phải phát hành ngay bản `v1.1.1` dù `v1.1.0` chưa từng đến tay người dùng. Vì vậy chỉ gắn tag `v1.1.0` sau khi mọi bản vá cần thiết đã được đưa vào `release/lab05` và vượt qua kiểm thử.

## 2. Ưu và nhược điểm của `upstream first` so với `release first`
| Tiêu chí | `upstream first` (`master` -> `release/*`) | `release first` (`release/*` -> `master`) |
|---|---|---|
| **Ưu điểm** | - Đảm bảo **không bao giờ quên** đưa bản vá về `master` (tránh lỗi tái xuất hiện — regression — ở phiên bản kế tiếp).<br>- Bản vá được kiểm thử ngay với bộ test mới nhất và CI trên `master` trước khi backport. | - **Tốc độ phản ứng sự cố production nhanh nhất:** Vá và phát hành bản `v1.0.1` trực tiếp trên đúng môi trường đang lỗi mà không bị chặn bởi thay đổi lớn trên `master`.<br>- Tránh rủi ro phải backport ngược khi code `master` đã refactor khác xa bản cũ. |
| **Nhược điểm** | - Thời gian ra bản vá cho khách hàng đang chạy production có thể chậm hơn nếu `master` đang bận hoặc có cấu trúc đã thay đổi nhiều. | - **Nguy cơ quên lan truyền** bản vá về `master` hoặc các nhánh `release/*` song song khác (như `release/lab05`), đòi hỏi quy trình kiểm toán chặt chẽ sau khi hotfix. |

## 3. Nếu quên lan truyền bản vá sang `release/lab05`, lệnh nào ở Phần F sẽ phát hiện ra?
Có **2 nhóm lệnh** ở Phần F phát hiện ngay lập tức:
1. **`git log --all --oneline --grep "cherry picked from commit <FIX_SHA>"`:** Chỉ hiển thị **1 bản** cherry-pick (trên `master`) thay vì **2 bản** (`master` và `release/lab05`).
2. **Vòng lặp kiểm thử hành vi đa phiên bản trên `v1.0.1`, `v1.1.0`, `master`:** Khi chạy `search_by_title([DigitalVideoDisc('The Lion King')], 'lion')`, nhánh/tag `v1.1.0` sẽ in **`0`** thay vì **`1`**.
- *(Ngoài ra, có thể dùng trực tiếp `git cherry -v origin/release/lab05 origin/release/lab04`: nếu quên lan truyền, commit sửa lỗi `<FIX_SHA>` sẽ hiện dấu `+` thay vì `-`.)*
