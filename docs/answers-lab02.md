# Câu hỏi thảo luận — Lab 02

## 1. Vì sao phải đồng bộ `master` trước khi mở Pull Request?
- **Phát hiện và xử lý xung đột (merge conflict) sớm ở cục bộ:** Tác giả nhánh tính năng là người hiểu rõ thay đổi của mình nhất nên cần tự giải quyết xung đột với các commit mới nhất trên `master` thay vì đẩy gánh nặng cho reviewer.
- **Kiểm chứng tính tương thích thực tế (integration check):** Ngay cả khi không có xung đột văn bản, thay đổi mới trên `master` vẫn có thể gây xung đột ngữ nghĩa (semantic conflict, ví dụ đổi chữ ký hàm hoặc thay đổi hành vi). Đồng bộ trước giúp chạy thử chương trình và unit test trên trạng thái kết hợp thực sự trước khi merge.
- **Giúp PR sạch và sẵn sàng merge ngay:** Tránh tình trạng PR bị báo "out-of-date" hoặc bị từ chối merge trên GitHub.

## 2. Khi nào KHÔNG được dùng `rebase`?
- **Quy tắc vàng (Golden Rule of Rebasing):** Tuyệt đối **không rebase các nhánh đã được chia sẻ công khai** hoặc có nhiều người cùng làm việc trên đó (như `master`, `release/*`, hoặc một `feature/*` đã push và có đồng đội đang checkout/tạo nhánh con từ đó).
- **Lý do:** `git rebase` viết lại lịch sử (tạo commit SHA mới thay thế commit cũ). Nếu lịch sử đã chia sẻ bị viết lại, đồng đội sẽ bị lệch nhánh (`diverged`), buộc phải force-push (`git push --force`) và rất dễ gây xung đột diện rộng hoặc mất commit.

## 3. Nhánh `feature/*` khác `topic/*` ra sao?
- **`feature/*`:** Dành cho các **chức năng sản phẩm mới** mang lại giá trị trực tiếp cho người dùng cuối (thường gắn với một User Story hoặc Use Case nghiệp vụ, ví dụ `feature/cart-print`, `feature/search-by-title`).
- **`topic/*`:** Dành cho các **công việc phụ trợ / kỹ thuật / tài liệu / cấu hình** không phải là một tính năng nghiệp vụ hướng người dùng (ví dụ `topic/pr-template`, `topic/use-case-diagram`, `topic/prepare-release-1.0.0`, `topic/ci-unit-tests`).
- Việc tách tiền tố giúp phân loại mục đích nhánh ngay khi nhìn vào danh sách nhánh, log lịch sử và danh sách Pull Request.
