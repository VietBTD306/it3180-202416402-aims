# Câu hỏi thảo luận — Lab 01

## 1. Cấu hình `--global` lưu ở đâu và khác gì với `--local`?
- **`--global`** lưu tại tệp `~/.gitconfig` (trên Windows là `C:\Users\<username>\.gitconfig`, hoặc `$XDG_CONFIG_HOME/git/config`), áp dụng cho **tất cả các repository** của người dùng hiện tại trên máy.
- **`--local`** (mặc định khi chạy trong một repo) lưu tại `.git/config` bên trong thư mục repository đó, chỉ áp dụng cho **riêng repository hiện tại** và có **độ ưu tiên cao hơn** `--global` (ghi đè cấu hình toàn cục khi trùng khóa, ví dụ dùng email công ty cho dự án riêng).

## 2. Vì sao nên dùng `git mv` thay vì xóa rồi tạo tệp mới hoặc di chuyển bằng trình quản lý tệp?
- `git mv <old> <new>` vừa di chuyển tệp trong working tree, vừa cập nhật trực tiếp vào staging area (index) trong một bước duy nhất (tương đương `mv` + `git rm` + `git add`).
- Khi tách commit đổi tên/di chuyển riêng biệt (không sửa nội dung tệp), Git nhận diện độ tương đồng 100% (`renamed`), giúp **bảo toàn lịch sử thay đổi (traceability)** của tệp khi tra cứu bằng `git log --follow` hoặc `git blame`, đồng thời giúp reviewer trên Pull Request xem diff rõ ràng (không bị hiểu nhầm là xóa toàn bộ tệp cũ và thêm tệp mới).

## 3. Nhánh `release/lab01` có phải là một baseline không?
- **Có.** Trong Quản lý cấu hình phần mềm (SCM), **baseline** là một mốc cấu hình (tập hợp các Configuration Items tại một thời điểm xác định) đã được rà soát, kiểm chứng và chốt lại làm cơ sở chính thức cho các bước phát triển hoặc phát hành tiếp theo.
- Nhánh `release/lab01` đánh dấu trạng thái ổn định hoàn chỉnh của sản phẩm sau Lab 01 (đã tổ chức package `aims/`, vượt qua kiểm thử và rà soát qua PR), đóng vai trò mốc đối chiếu cố định để kiểm toán hoặc quay lại khi cần. (Ở các Lab sau, việc gắn **annotated tag** như `v0.1.0`, `v1.0.0` và bật Branch Protection sẽ làm baseline trở nên bất biến hoàn toàn).

## 4. Vì sao không nên commit thẳng lên `master` dù làm việc một mình?
- **Cô lập thay đổi & giữ `master` luôn ở trạng thái chạy được (always deployable):** Mọi thử nghiệm, refactor dở dang đều nằm trên nhánh riêng, tránh làm hỏng bản chính.
- **Tạo cơ hội tự review (self-review) qua Pull Request:** Xem lại toàn bộ diff trên GitHub UI giúp phát hiện sớm lỗi logic, file thừa, hoặc vi phạm quy chuẩn trước khi hợp nhất.
- **Lưu vết kiểm toán (audit trail) và hỗ trợ hoàn tác an toàn:** Mỗi PR gắn với mục đích, mô tả, kiểm thử và một đơn vị hợp nhất rõ ràng, dễ `git revert` khi phát sinh sự cố.
- **Tạo thói quen tuân thủ quy trình nhóm & sẵn sàng tích hợp CI:** Khi dự án mở rộng có thêm thành viên hoặc bật GitHub Actions, quy trình nhánh + PR giúp kiểm thử tự động chạy trước khi code vào `master`.
