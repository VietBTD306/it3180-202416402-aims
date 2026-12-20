# Câu hỏi thảo luận — Lab 03

## 1. Merge base là gì?
- **Merge base** là **commit tổ tiên chung gần nhất** (lowest common ancestor) giữa hai nhánh (hoặc hai commit) trong đồ thị lịch sử Git, có thể tra cứu bằng lệnh `git merge-base <branchA> <branchB>`.
- Khi thực hiện hợp nhất 3 chiều (3-way merge), Git so sánh thay đổi của nhánh hiện tại so với **merge base** và thay đổi của nhánh cần gộp so với **merge base**:
  - Nếu chỉ một bên sửa một dòng so với merge base -> Git tự động áp dụng thay đổi đó.
  - Nếu cả hai bên cùng sửa cùng một vùng dòng khác nhau so với merge base -> Git báo **merge conflict** và yêu cầu con người phân giải.

## 2. Vì sao trên nhánh `master` và `release/*` bắt buộc phải dùng `git revert` thay vì `git reset`?
- **`git reset` viết lại lịch sử (destructive):** Nó di chuyển con trỏ nhánh lùi về commit cũ và xóa bỏ các commit sau đó khỏi nhánh, đòi hỏi phải `git push --force` để cập nhật lên remote. Trên nhánh chung (`master`, `release/*`), điều này vừa bị Branch Protection chặn, vừa làm sai lệch lịch sử của mọi thành viên khác đang kéo code từ nhánh đó.
- **`git revert` bảo toàn lịch sử (non-destructive):** Nó tạo một **commit mới** mang các thay đổi đảo ngược của commit cũ, đi qua Pull Request và kiểm thử bình thường. Nhờ vậy lịch sử nhánh chung chỉ tiến về phía trước, đảm bảo tính **kiểm toán (auditability)** và **truy vết (traceability)** trong SCM (biết rõ thay đổi nào từng được đưa vào, khi nào và vì sao bị hoàn tác).
