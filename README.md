# premo-lab

Kiểm chứng số học (census) các con số trong abstract của PreMo — đọc
quỹ đạo chuyển động từ hidden state của VLM đóng băng cho robot thao tác,
thay vì sinh lệnh text chậm và thô.

**Nguồn:** arXiv:2612.47921, Wu, Li, Zhang, nộp 30/12/2026. Chỉ đọc
abstract chính thức trên arXiv; không chạy mô hình/robot gốc. Mọi tỉ lệ
chính xác dùng `Fraction`, thư viện chuẩn thuần.

## Abstract nói gì

- VLM đóng băng đã mã hóa quỹ đạo cánh tay dự định trong hidden state
  trước khi decode. PreMo-Tok là token hóa B-spline thô→mịn mà mọi
  prefix đều decode thành quỹ đạo hoàn chỉnh; probing cho thấy hidden
  state sâu nắm cả đích đến lẫn đường đi toàn cục, và quỹ đạo thô thực
  thi trực tiếp đạt thành công LIBERO "comparable" (ngang) lệnh text
  của chính VLM — không in con số nào cho bước probing này.
- PreMo đọc quỹ đạo thô trong **một lượt prefill** rồi để policy nhẹ
  điều kiện hình học bổ sung mức mịn bằng cách tiếp nối cùng chuỗi
  token.
- Trên LIBERO: thành công **+8,8 điểm phần trăm** so với agent sinh
  text dùng cùng VLM và harness, thời gian tới thành công **−54%**.
- Zero-shot sang task/môi trường chưa thấy, gồm robot thật: **93,3%**
  trên **4 task** robot vật lý.
- Abstract không in: thành công tuyệt đối LIBERO của hai phía, số
  episode/task, CI/seed, tên/kích thước VLM, kích thước policy nhẹ và
  dữ liệu huấn luyện nó, số trial/task robot thật, thành công từng
  task, định nghĩa thời gian tới thành công, con số zero-shot nào khác
  ngoài 93,3%.

## Phát hiện

1. **93,3% giấu mẫu số, và 4 task giấu phân bố:** mẫu số nhỏ nhất khớp
   93,3% là **14/15**; nếu trial chia đều 4 task thì nhỏ nhất là
   **56/60** (15 trial/task). Khoảng Wilson 95% tương ứng là
   [70,2%; 98,8%] ở 14/15 và [84,1%; 97,4%] ở 56/60 — abstract không in
   số trial nên người đọc không biết con số chắc tới đâu. Nếu 93,3% là
   trung bình 4 task, task tệ nhất có thể chỉ **73,2%** (khi ba task
   còn lại 100%); ở phân bố lệch nhất của 56/60, task tệ nhất là 11/15
   = 73,3% trong khi ba task kia hoàn hảo. Thành công từng task không
   in.
2. **+8,8 điểm không có nền thì không đọc được độ lớn:** nền tối đa còn
   cộng được là 91,2%. Ở nền 50% gain là +17,6% tương đối, cắt 17,6%
   thất bại; ở nền 80% là +11,0% tương đối nhưng cắt 44,0% thất bại;
   ở nền 90% cắt tới 88,0% thất bại. Cùng một con số headline tương
   thích với cải thiện vừa phải lẫn gần như xóa sạch thất bại — abstract
   chỉ in chênh lệch, không in hai mức tuyệt đối.
3. **Chênh 8,8 điểm cần cỡ mẫu mà abstract không cho thấy:** xấp xỉ
   chuẩn không ghép cặp (power 80%, alpha 5%) cần 499 episode/nhánh ở
   nền 50%, 263 ở nền 80%, 104 ở nền 90%. Ở nền 80% với 100
   episode/nhánh, nửa độ rộng khoảng 95% của chênh lệch là ±9,98 điểm
   — rộng hơn chính gain 8,8. Ghép cặp cùng episode/task có thể thu hẹp
   khoảng, nhưng abstract không in số episode, cách ghép cặp hay CI.
4. **−54% thời gian tới thành công là 0,46×, nhưng điều kiện hóa trên
   thành công:** hệ số nhanh tương đương 2,174× nếu cùng lượng việc.
   Abstract không nói thời gian là mean hay median, chỉ tính episode
   thành công hay mọi episode, gồm suy luận hay chỉ chuyển động. Nếu
   chỉ tính episode thành công, tập episode thành công của hai phía
   khác nhau (PreMo thành công thêm 8,8 điểm episode khó hơn), nên
   −54% không trực tiếp thành thông lượng. Minh họa bỏ qua thời gian
   episode thất bại: thành công trên đơn vị thời gian gấp 2,56× (nền
   50%) hoặc 2,41× (nền 80%) — là minh họa, không phải số đo.
5. **"Frozen VLM" không có nghĩa không huấn luyện:** policy nhẹ bổ sung
   mức mịn phải được huấn luyện ở đâu đó; abstract không in kích thước
   policy, dữ liệu demonstration, hay chi phí huấn luyện, và cũng không
   nêu tên/kích thước VLM đóng băng. Phần đóng góp của quỹ đạo thô
   (probing "comparable" text, không số) so với policy học thêm vì thế
   không tách được từ abstract: gain +8,8 điểm có thể đến từ biểu diễn,
   từ policy, hoặc cả hai.
6. **Zero-shot chỉ có một con số:** tuyên bố chuyển giao zero-shot sang
   task/môi trường chưa thấy được đỡ duy nhất bằng 93,3% trên 4 task
   robot thật; không có con số nào cho task chưa thấy trong mô phỏng,
   không nêu 4 task là gì, chọn thế nào, hay baseline text-agent trên
   cùng robot thật đạt bao nhiêu — nên không biết phần zero-shot nào
   thuộc về PreMo so với VLM nền.

## Chạy

```bash
python3 -m unittest -v   # 16 test
python3 benchmark.py     # 6 bảng census
```

## English summary

Arithmetic census of the PreMo abstract (arXiv:2612.47921, submitted
30 Dec 2026): decoding motion trajectories from a frozen VLM. Findings:
the 93.3% real-robot rate hides its denominator (smallest match 14/15;
56/60 if trials split evenly over 4 tasks, Wilson [84.1%, 97.4%]), and
as a 4-task mean the worst task could be 73.2%; the +8.8-point LIBERO
gain has no printed base (failure cut ranges from 17.6% at a 50% base
to 88.0% at 90%); detecting an 8.8-point gap needs roughly 104–499
episodes per arm depending on base, and at 100/arm the 95% half-width
(±9.98 points at an 80% base) exceeds the gain itself; the −54%
time-to-success is 0.46× (2.174× speedup) but conditioned on success
with no stated definition; the "frozen VLM" still needs a trained
lightweight policy whose size/data are not in the abstract; and the
zero-shot claim rests on the single 93.3% figure with no text-agent
baseline on the real robot. Pure standard library, exact `Fraction`
arithmetic, 16 tests.
