# BO CUC TAP TIN - WEBAPP HOA HOC 11

**MOI: Chi co `index.html` tai thu muc ngoai cung.** Tat ca cac tep ho tro nam trong thu muc `DuLieu_HoaHoc11`.

```text
WebApp_Hoa11_5TroChoi_BoCucMoi/
|-- index.html             <-- Nhan dup de mo WebApp ngoai tuyen
`-- DuLieu_HoaHoc11/      <-- Tat ca tep con lai
    |-- server.py
    |-- CHAY_MAY_CHU_WINDOWS.bat
    |-- de_on_tap_3_lan.json
    |-- ngan_hang_128_cau_khong_trung.json
    |-- ngan_hang_36_dung_sai.json
    |-- Tai_lieu_GIAO_VIEN_164_cau.docx
    |-- Tai_lieu_HOC_SINH_164_cau.docx
    |-- H11_DE_ON_TAP... (03 tep goc; ten goc duoc giu nguyen)
    `-- README.md, bao cao, anh xem truoc
```

**Ngoai tuyen:** Mo tep `index.html` o ngoai cung.

**Luu ket qua tap trung:** Mo thu muc `DuLieu_HoaHoc11`, chay `CHAY_MAY_CHU_WINDOWS.bat`, sau do mo `http://127.0.0.1:8765/` tren may chu; may hoc sinh truy cap bang IP LAN cua may chu. Tep `server.py` tu tim `../index.html`; co so du lieu SQLite duoc tao ngay trong thu muc `DuLieu_HoaHoc11`. Khong duoc doi ten hoac di chuyen rieng file `index.html` ra khoi thu muc goc.

**Luu y:** Ba tep de goc nay duoc dat thang trong `DuLieu_HoaHoc11`, khong co thu muc `nguon_de_goc` ben trong nua. Khong can mo JSON de chay ngoai tuyen vi du lieu da duoc nhung trong HTML.

---

# HÓA HỌC 11 – WEBAPP 5 TRÒ CHƠI VÀ 3 ĐỀ THI LUYỆN TẬP CHƯƠNG 1

**Tác giả giải pháp:** Giáo viên Lê Bá Nhẫn – Trường THPT Hòn Đất (Tỉnh An Giang).

## MỚI: Thi luyện đề trực tiếp từ 3 DOCX nguồn

Mở `index.html` và chọn **Thi luyện đề**. Học sinh nhập tên, lớp, chọn đề **Lần 1 / Lần 2 / Lần 3**, làm trực tiếp trong WebApp với đồng hồ 50 phút, lưu lựa chọn và nộp bài. Có thể xem lại toàn bộ đề: **nguyên văn câu hỏi, đáp án đúng và lời giải gốc** sau khi nộp. Các công thức nhúng trong Word được kết xuất thành hình và nhúng vào HTML, không phụ thuộc Internet.

Cấu trúc một đề theo hướng dẫn: **Phần I 18 câu A–D; Phần II 4 cụm Đúng/Sai x 4 ý; Phần III 6 câu trả lời ngắn**. Tổng thang **10 điểm luyện tập**: A–D 18 × 0,25 điểm = 4,5 điểm; Đúng/Sai 4 nhóm tối đa 1 điểm mỗi nhóm, áp dụng bậc 0 / 0,1 / 0,25 / 0,5 / 1 cho 0 / 1 / 2 / 3 / 4 ý đúng; trả lời ngắn 6 × 0,25 điểm = 1,5 điểm. Đây là cách tính cho luyện tập, không tuyên bố là thang chấm chính thức của trường.

**Đề Lần 2 có hai mục ghi Câu 13, thực tế 19 mục A–D.** Mục xuất hiện thứ hai được trình bày như câu thưởng *không tính điểm*, nhằm giữ nguyên nội dung nguồn và vẫn đúng thang 10.

**Lưu ý nghiêm trọng về nội dung sơ cứu:** Đề Lần 1 Câu 17 khuyên dùng giấm cho bỏng vôi; đề Lần 3 Câu 9 khuyên dùng nước vôi/kem đánh răng khi ong đốt. Những lời khuyên này có thể không an toàn, **không được dùng như hướng dẫn sơ cứu**. Hai câu được gắn cảnh báo, không dùng để xét đúng/sai, vẫn bảo lưu đủ 0,25 điểm cho học sinh để tránh thiệt thòi. Giáo viên cần thẩm định và thay câu trước khi tổ chức thi chính thức.

**Giới hạn xác minh:** Đáp án và lời giải là **theo ba đề nguồn**. Mã chấm và bố cục đã được kiểm thử, nhưng toàn bộ lời giải khoa học, đặc biệt kết quả tính toán và các nội dung y tế, **chưa được thẩm định độc lập 100%**. Xem `BAO_CAO_DOI_CHIEU_DE.md` và đối chiếu với ba DOCX gốc trong thư mục `DuLieu_HoaHoc11/` trước khi dùng làm bài thi tính điểm chính thức.

### Lưu kết quả học sinh

- **Ngoại tuyến:** mở trực tiếp `index.html`; kết quả lưu trong trình duyệt thiết bị khi trình duyệt cho phép.
- **Tập trung:** chạy `CHAY_MAY_CHU_WINDOWS.bat` (Windows) hoặc `python3 server.py --host 0.0.0.0 --port 8765` trên máy chủ; mở URL máy chủ trong cùng mạng. Khi học sinh đồng ý chia sẻ tên/lớp và kết quả, máy chủ SQLite ghi bài nộp và tính điểm lại từ dữ liệu đề. Cần giữ bí mật `TEACHER_TOKEN`; chỉ sử dụng trong LAN tin cậy khi chưa có HTTPS.

### Tệp chính

`../index.html` – 5 game và 3 đề; `server.py` – lưu/kiểm tra điểm qua SQLite; `de_on_tap_3_lan.json` – toàn bộ ba đề và giải thích; ba DOCX nguồn đặt trong `DuLieu_HoaHoc11/`; `BAO_CAO_DOI_CHIEU_DE.md` – các điểm cần rà soát. Hai tài liệu Word 164 câu là tài liệu ngân hàng luyện tập **trước khi thêm ba đề mới**, không phải sách giải của ba đề mới.

---

## CÁC CHỨC NĂNG GIỮ TỪ BẢN 5 TRÒ CHƠI


**Tên tác giả giải pháp:** Giáo viên: Lê Bá Nhẫn – Trường THPT Hòn Đất (Tỉnh An Giang).

## 1. Tính năng

WebApp bao gồm: Sứ mệnh Cân Bằng; Đấu trường Le Châtelier; Hành trình Ion kỳ diệu; Thám tử Proton; Chuyến tàu Hóa học.

Bên cạnh 128 câu trắc nghiệm A–D không trùng mã, bản này có 36 câu Đúng/Sai mới (12 câu mỗi phần). Các nhóm câu hỏi được gắn mức độ nhận thức, nội dung và lời giải; có thể lọc và làm bài 10 câu một lượt. Khi nộp bài, học sinh nhận trang tổng kết chứa **từng câu hỏi, đáp án đúng và lời giải**; với game riêng, bản tổng kết giữ giao diện đặc trưng của từng trò chơi.

Tên, lớp: nhập trong ô **Hồ sơ học tập dùng chung** ở trang chủ, nhấn **Lưu hồ sơ** trước khi làm bài. Học sinh có thể bật hoặc tắt việc cho phép lưu tập trung. Tiến độ ở từng game được lưu trong trình duyệt theo khóa riêng.

Hướng dẫn theo từng trò chơi, ngân hàng, Đúng/Sai, giáo viên có trong mục **❓ Hướng dẫn** của WebApp.

## 2. Chạy không cần Internet — chỉ lưu trên thiết bị

Nhấp đúp `index.html`, mở bằng Chrome/Edge/Firefox. Không cài thêm thư viện, không sử dụng CDN.

- Làm bài, xem lời giải, luyện Đúng/Sai và năm trò chơi.
- Kết quả được lưu trong bộ nhớ trình duyệt khi trình duyệt cho phép. Việc lưu ở địa chỉ `file://` phụ thuộc cấu hình và trình duyệt.
- Trong **Tiến độ**, có thể sao lưu JSON và xuất CSV, khôi phục trên cùng loại WebApp.
- **Không có thống kê chung trên nhiều thiết bị khi chỉ mở file HTML**. Các con số ở chế độ này được ghi chú rõ là cục bộ.

## 3. Chạy chế độ máy chủ — lưu kết quả nhiều học sinh

Cần máy tính chủ cài **Python 3.10+** (không cần cài các gói pip). Giữ nguyên cả thư mục gốc chứa `index.html` và thư mục `DuLieu_HoaHoc11` trên máy chủ. Cơ sở dữ liệu SQLite `du_lieu_hoc_sinh.sqlite3` tự được tạo khi chạy, **không nằm trong bản ZIP gốc**.

**Trên Windows, cách dễ nhất:** chạy `CHAY_MAY_CHU_WINDOWS.bat`, tự đặt mã truy cập giáo viên và làm theo hướng dẫn. Có thể khởi chạy thủ công:

```bat
set TEACHER_TOKEN=NhapMotMaBiMatDaiDuyNhat
py -3 server.py --host 0.0.0.0 --port 8765
```

**Trên macOS/Linux:**

```bash
TEACHER_TOKEN='NhapMotMaBiMatDaiDuyNhat' python3 server.py --host 0.0.0.0 --port 8765
```

Trong cùng máy: mở `http://127.0.0.1:8765/`. Trên các thiết bị khác trong cùng mạng nội bộ: mở `http://DIA_CHI_IP_MAY_CHU:8765/` (ví dụ `http://192.168.1.10:8765/`). Cần cho phép cổng 8765 qua tường lửa của máy chủ nếu cần. **Không thể dùng URL localhost của máy học sinh để truy cập máy chủ giáo viên.**

Khi mở qua máy chủ:

1. Trang chủ ghi nhận **mã trình duyệt ẩn danh** để tính số thiết bị truy cập và số lượt mở trang.
2. Học sinh nhập tên, lớp; nếu tích chọn đồng ý lưu trên máy chủ thì khi hoàn thành bài, dữ liệu gửi tới SQLite.
3. Trang chủ hiển thị: số **thiết bị truy cập** (không phải số người thật), **lượt mở trang**, **học sinh đã làm bài** (cặp tên + lớp), **học sinh đã thi thử**, **lượt thi thử**, **tổng số bài nộp**.
4. Giáo viên mở mục **🔐 Giáo viên**, nhập đúng `TEACHER_TOKEN`, xem danh sách kết quả, xuất CSV.
5. Chế độ trực tuyến bị mất kết nối: bài nộp đủ điều kiện được giữ trong hàng đợi của cùng trình duyệt và đồng bộ khi kết nối trở lại; học sinh không nên xóa dữ liệu trình duyệt trước khi đồng bộ.

**Quan trọng về bảo vệ dữ liệu học sinh:**

- Có thông báo và hộp tích tự nguyện đồng ý lưu tên, lớp và bài làm tập trung.
- Mã truy cập giáo viên **không được ghi vào mã HTML**; cấu hình trên máy chủ bằng biến môi trường.
- Cơ sở dữ liệu chỉ nằm tại máy tính chạy `server.py`. Cần bảo vệ file, phân quyền truy cập máy và sao lưu có kiểm soát.
- Máy chủ mẫu dùng HTTP, chỉ nên triển khai trong mạng LAN đáng tin cậy. Muốn đưa lên Internet hoặc quản lý dữ liệu học sinh ở quy mô trường, hãy bổ sung HTTPS, tài khoản giáo viên, phân quyền, quy định lưu/xóa dữ liệu và chính sách bảo mật phù hợp.
- Điểm do game con gửi được ghi nhận là **kết quả do game báo cáo**, không có khả năng chống gian lận tuyệt đối. Điểm bài Đúng/Sai và luyện chung được máy chủ tính lại theo ngân hàng câu hỏi của hệ thống.
- Số lượng học sinh dựa vào tên+lớp không phải định danh tuyệt đối: hai học sinh trùng tên và lớp có thể được tính chung; một học sinh đổi cách viết tên có thể bị tính thành hai.

## 4. Cách dùng của học sinh

1. Mở trang chủ; nhập họ tên + lớp, bấm **Lưu hồ sơ**.
2. Chọn 1 trong 5 game, vào trạm/ga/hồ sơ và làm câu hỏi; xem hướng dẫn trong game và màn hình phản hồi.
3. Vào **Ngân hàng** để tìm câu trắc nghiệm theo chủ đề và mức độ; bấm **Luyện 10 câu**.
4. Vào **Đúng/Sai**, chọn phần học và mức độ, bấm **Bắt đầu 10 nhận định**. Chọn Đúng/Sai từng câu, nhấn **Nộp bài** khi xong; xem lại nguyên câu, đáp án và lời giải.
5. Vào **Tiến độ** để xem kết quả cá nhân, xuất CSV/JSON khi cần.

## 5. Cách dùng của giáo viên

1. Hướng dẫn học sinh nhập tên và lớp, chọn game / nội dung phù hợp mục tiêu tiết học.
2. Giáo viên sử dụng đề và 2 tài liệu Word (164 câu) để dạy, luyện tập và tổ chức thi.
3. Nếu muốn thống kê toàn lớp, khởi chạy máy chủ theo Mục 3 và cung cấp URL máy chủ cho học sinh (không chia sẻ mã giáo viên).
4. Mở mục **🔐 Giáo viên**, nhập mã quản trị chỉ giáo viên biết; xem bảng học sinh tham gia, điểm, thời gian và xuất CSV.
5. Các thao tác thêm, sửa câu hỏi trong từng game vẫn hoạt động **cục bộ trong trình duyệt**. Chỉnh sửa ở một máy không tự đồng bộ đến máy khác; cần phát triển thêm hệ thống quản trị máy chủ nếu cần chức năng này.

## 6. Dữ liệu/nguồn và giới hạn nội dung

- `ngan_hang_128_cau_khong_trung.json`: 128 câu A–D (60 câu đã chuẩn hóa từ ba tài liệu cung cấp + 68 câu bổ sung được biên soạn).
- `ngan_hang_36_dung_sai.json`: 36 câu Đúng/Sai mới được biên soạn theo kiến thức nguồn, không phải câu chép nguyên văn.
- Hai tệp Word 164 câu: giáo viên có phần lí thuyết, sơ đồ tư duy, đáp án; học sinh không có đáp án. Tổng 128 + 36 = 164 đơn vị câu hỏi.
- Kho 180 câu ban đầu **không đồng nghĩa** đã chuẩn hóa đủ 180 câu. Những câu có công thức thiếu, dữ kiện bị lỗi hoặc đáp án chưa nhất quán vẫn cần thẩm định.

## 7. Thành phần bàn giao

| Tên | Chức năng |
|---|---|
| `index.html` | WebApp duy nhất, chạy được ngoại tuyến và qua máy chủ |
| `server.py` | API Python; lưu SQLite; thống kê khách truy cập/học sinh/bài nộp; báo cáo giáo viên |
| `CHAY_MAY_CHU_WINDOWS.bat` | Trợ giúp khởi động máy chủ tại Windows |
| `ngan_hang_128_cau_khong_trung.json` | Dữ liệu trắc nghiệm |
| `ngan_hang_36_dung_sai.json` | Dữ liệu Đúng/Sai |
| `Tai_lieu_GIAO_VIEN_164_cau.docx` | Word giáo viên |
| `Tai_lieu_HOC_SINH_164_cau.docx` | Word học sinh |
| `BAO_CAO_KIEM_THU.md` | Phạm vi đã kiểm thử và giới hạn |

## 8. Kiểm thử

- Đã kiểm tra cú pháp JavaScript; render giao diện và hoàn thành 10 câu Đúng/Sai, 10 câu luyện A–D; xem trang kết quả toàn bộ câu và lời giải; mở cả 5 game; giao diện 390 px không tràn ngang.
- Đã kiểm tra API bằng HTTP trực tiếp: ghi lượt truy cập, bài Đúng/Sai, chống trùng mã lượt nộp, từ chối mã giáo viên sai, xác thực mã đúng, tính lại điểm câu có đáp án xác định.
- Môi trường Chromium kiểm thử bị chặn điều hướng đến HTTP localhost và URL tệp, vì vậy chưa kiểm thử toàn bộ thao tác **trình duyệt ↔ máy chủ** trong một lượt tự động. Nên thử trên mạng nội bộ trường trước khi triển khai chính thức.
