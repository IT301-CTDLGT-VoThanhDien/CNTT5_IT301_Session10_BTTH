# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ...............................  Mã sinh viên: ...............

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Ghi hai sự cố liên tiếp và ghi khi nhật ký đã đầy | `test_em_note_ghi_theo_thu_tu_cu_den_moi`, `test_em_note_bo_dong_cu_nhat_khi_day` | Hai test thất bại. Dòng mới nằm ở đầu và khi đầy thì dòng mới nhất trước đó bị đẩy ra. | Sửa | Đổi `room.log.appendleft(text)` thành `room.log.append(text)` để ghi vào bên phải. Khi đầy, `deque` tự bỏ dòng cũ nhất ở bên trái. | Hai test đều qua. `list(room.log)` khớp thứ tự từ cũ đến mới. |
| `peek_next` | Hàng chờ rỗng và hàng chờ có hai thí sinh | `test_em_peek_next_hang_cho_rong`, `test_peek_next` | Hàng rỗng gây `IndexError`. Hàng có thí sinh trả đúng mã đầu hàng. | Sửa | Kiểm tra hàng rỗng trước `room.waiting[0]` và trả `None` ngay. | Hai test đều qua. |
| `move_all_to_backup` | Hàng rỗng, hàng có ba thí sinh và hàng dài đến 100 000 phần tử | `test_move_all_to_backup` và bảng `timeit` bên dưới | Test thứ tự qua. Mỗi lần `queue.pop(0)` dồn các phần tử còn lại trong list, nên lấy hết mất O(n²). | Loại bỏ cách làm cũ | Tạo list kết quả bằng `list(room.waiting)`, rồi gọi `room.waiting.clear()` trên chính `deque`. Tổng thời gian O(n). | Test qua. Hàng rỗng trả `[]`. Số đo tăng khoảng hai lần khi n gấp đôi. |
| `waiting_position` | Mã ở đầu và cuối, mã vắng mặt, hàng rỗng và hàng dài có mã lặp | `test_waiting_position` và kiểm tra trực tiếp trên hàng 100 000 phần tử | Test có sẵn qua. Vòng lặp trả vị trí xuất hiện đầu tiên tính từ 1 hoặc `None` nếu hết hàng. | Giữ | Duyệt tuần tự, dừng khi tìm thấy mã. Thời gian xấu nhất O(n). | Test qua. Hàng rỗng và mã vắng mặt trả `None`. |

Bảng số đo `move_all_to_backup` chạy bằng `python do_thoi_gian.py` trên Python 3.12.10. Mỗi số là trung vị của 7 lần gọi. `timeit` chuẩn bị hàng chờ mới đủ n phần tử trước mỗi lần đo. Tỉ lệ so với dòng trước trong cùng phiên bản. Tệp mẫu của lab Session 10 không có trong thư mục môn học đã kiểm tra, nên chương trình đo được viết theo các cỡ n trong đề.

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---|---|---|---|
| 25 000 | 50,8505 | — | 0,2797 | — |
| 50 000 | 196,8680 | 3,87× | 0,5364 | 1,92× |
| 100 000 | 798,6190 | 4,06× | 1,1814 | 2,20× |

Bản AI gốc chạy 7 test có `3 failed, 4 passed`. Bản đã sửa có `7 passed`.

**Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai?**

Test ghi nhật ký chỉ kiểm tra nội dung có mặt, còn test xem đầu hàng luôn dùng hàng có thí sinh. Test chuyển hàng chỉ dùng ba mã nên kiểm tra được thứ tự mà bỏ sót chi phí dồn phần tử khi hàng dài.

**Ghi nhận sử dụng AI**

- Đầu vào gửi cho Codex gồm bốn ảnh chụp đề bài, không kèm câu lệnh bằng văn bản. Codex hỗ trợ thêm test, sửa Phần C, đo thời gian và soạn nhật ký này.
- Nhận định trong mã AI gốc cho rằng `appendleft` giúp đọc nhật ký dễ hơn. Hai test về thứ tự và nhật ký đầy cho thấy cách ghi đó đảo thứ tự và loại sai dòng khi bộ đệm đầy.
- Ý kiến của sinh viên về câu trả lời của Codex và bằng chứng (sinh viên tự điền) ...............................
