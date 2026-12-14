"""Lab Session 02 - kiểm cấu trúc trang hồ sơ cá nhân theo từng chặng.

    python kiem_tra.py 1          kiểm chặng 1
    python kiem_tra.py 3          kiểm từ chặng 1 đến chặng 3
    python kiem_tra.py            kiểm cả năm chặng có kiểm tự động (như gõ số 5)
    python kiem_tra.py nang-cao   kiểm cả năm chặng cùng phần Nâng cao

Mặc định kiểm tệp starter/index.html. Kiểm tệp khác: thêm đường dẫn vào cuối lệnh,
ví dụ  python kiem_tra.py 3 duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục Bai thuc hanh.")

# ----- đọc số chặng ở đầu lệnh -----
CAC_CHANG = ("1", "2", "3", "4", "5", "nang-cao")
doi_so = sys.argv[1:]
chang = "5"
if doi_so and doi_so[0] in CAC_CHANG:
    chang = doi_so.pop(0)
elif doi_so and not doi_so[0].lower().endswith((".html", ".htm")):
    sys.exit(f"Không hiểu \"{doi_so[0]}\". Sau kiem_tra.py ghi một trong: 1, 2, 3, 4, 5, nang-cao.")
sys.argv[1:] = doi_so
nang_cao = chang == "nang-cao"
toi = 5 if nang_cao else int(chang)

k = BaiKiem(__file__, "Lab Session 02, " + ("chặng 1 đến 5 và phần Nâng cao" if nang_cao else "chặng 1" if toi == 1 else f"chặng 1 đến {toi}"))

# ----- Chặng 1 -----
k.nhom("Chặng 1 - Thư mục dự án và bộ khung chuẩn")
k.co_tep("images/", "Thư mục images nằm cạnh index.html", "Tạo thư mục images trong thư mục dự án.")
k.co_tep("images/chan-dung.png", "Ảnh chan-dung.png nằm trong thư mục images", "Chuyển tệp ảnh vào thư mục images.")
k.khong_co_tep("chan-dung.png", "Không còn bản ảnh nằm ngoài thư mục images", "Ảnh chỉ để một nơi: trong images.")
k.bo_khung(tieu_de="Hồ sơ của An Nhiên")

# ----- Chặng 2 -----
DAN_Y = [(1, "Khúc An Nhiên"), (2, "Giới thiệu"), (2, "Kỹ năng"), (3, "Kỹ năng chuyên môn"), (3, "Kỹ năng làm việc"),
         (2, "Dự án nhỏ"), (3, "Bản thiết kế ứng dụng nhắc lịch học"), (3, "Trang hồ sơ cá nhân"), (2, "Học vấn")]
if nang_cao:
    DAN_Y.append((2, "Lời thầy dặn"))
DAN_Y.append((2, "Liên hệ"))
if toi >= 2:
    k.nhom("Chặng 2 - Tiêu đề và đoạn văn")
    k.dan_y(DAN_Y)
    k.noi_dung("Sinh viên năm nhất ngành Công nghệ thông tin.", "p", "Câu giới thiệu dưới tên nằm trong một đoạn văn")
    k.chu_rieng("đang tìm nhóm làm bài tập lớn", "strong", "Cụm \"đang tìm nhóm làm bài tập lớn\" được đánh dấu là nội dung quan trọng (chỉ cụm đó)")
    k.noi_dung("Mình thích những trang web gọn, đọc được trên điện thoại.", "p", "Mục Giới thiệu: đoạn thứ nhất là một đoạn văn")
    k.noi_dung("Ngoài giờ học, mình vẽ sơ đồ ghi chép bài và chạy bộ quanh sân ký túc xá.", "p", "Mục Giới thiệu: đoạn thứ hai là một đoạn văn")
    k.thuoc_muc("Giới thiệu", "p", "Mục Giới thiệu có hai đoạn văn riêng", so=2)
    k.noi_dung("Bài cuối môn thiết kế giao diện: năm màn hình cho điện thoại.", "p", "Mô tả dự án thứ nhất là một đoạn văn")
    k.noi_dung("Chính là trang này, viết bằng HTML ở buổi thực hành đầu tiên.", "p", "Mô tả dự án thứ hai là một đoạn văn")
    k.noi_dung("Mình nhận góp ý về trang này qua hai địa chỉ dưới đây.", "p", "Câu mở đầu mục Liên hệ là một đoạn văn")

# ----- Chặng 3 -----
if toi >= 3:
    k.nhom("Chặng 3 - Ảnh chân dung và danh sách kỹ năng")
    k.anh("images/chan-dung.png", "Ảnh chân dung", goc=(400, 400), rong=200)
    k.danh_sach("ul", ["Dựng trang HTML có cấu trúc chuẩn", "Vẽ bản thiết kế giao diện", "Soạn thảo văn bản và làm bảng tính"],
                "Ba kỹ năng chuyên môn là một danh sách không thứ tự")
    k.danh_sach("ul", ["Ghi chép bằng sơ đồ", "Thuyết trình trước lớp", "Làm việc nhóm ba đến năm người"],
                "Ba kỹ năng làm việc là một danh sách không thứ tự")
    k.thuoc_muc("Kỹ năng chuyên môn", "ul", "Danh sách kỹ năng chuyên môn nằm dưới tiêu đề của nó")
    k.thuoc_muc("Kỹ năng làm việc", "ul", "Danh sách kỹ năng làm việc nằm dưới tiêu đề của nó")

# ----- Chặng 4 -----
if toi >= 4:
    k.nhom("Chặng 4 - Liên kết mở ở tab mới")
    k.lien_ket("Trang cá nhân trên mạng của An Nhiên", "Liên kết tới trang cá nhân trên mạng: đúng địa chỉ, mở ở tab mới",
               href="https://example.com/an-nhien", tab_moi=True)
    k.lien_ket("Thư mục bài tập đã nộp", "Liên kết tới thư mục bài tập: đúng địa chỉ, mở ở tab mới",
               href="https://example.com/an-nhien/bai-tap", tab_moi=True)
    k.thuoc_muc("Liên hệ", "a", "Hai liên kết nằm trong mục Liên hệ", so=2)

# ----- Chặng 5 (và bảng mở rộng của phần Nâng cao) -----
# "#": ô tiêu đề; "^": chỗ thuộc về ô ở hàng trên trải xuống; "<": chỗ thuộc về ô bên trái trải sang
DAU = [["#Giai đoạn", "#Nơi học", "#Xếp loại", "#Điểm trung bình"]]
THAN = [["2023 đến 2026", "Trường trung học phổ thông Đồi Sim", "Giỏi", "8,6"],
        ["Hè 2026", "Lớp tin học cơ bản ở nhà văn hóa phường", "Đạt", "9,0"],
        ["2026 đến nay", "Ngành Công nghệ thông tin, năm thứ nhất", "Chưa có kết quả học kỳ I", "<"]]
if toi >= 5 and not nang_cao:
    k.nhom("Chặng 5 - Bảng học vấn")
    k.bang("Bảng học vấn", dau=DAU, than=THAN)
    k.thuoc_muc("Học vấn", "table", "Bảng nằm trong mục Học vấn")
if nang_cao:
    k.nhom("Chặng 5 và phần Nâng cao - Bảng học vấn mở rộng, trích dẫn, ghi chú cuối trang")
    k.bang("Bảng học vấn mở rộng", dau=DAU,
           than=[["2019 đến 2023", "Trường trung học cơ sở Cầu Mây", "Giỏi", "8,9"],
                 ["2023 đến 2026", "Trường trung học phổ thông Đồi Sim", "^", "8,6"]] + THAN[1:],
           chan=[["Điểm trung bình tính theo thang 10.", "<", "<", "<"]])
    k.thuoc_muc("Học vấn", "table", "Bảng nằm trong mục Học vấn")
    k.noi_dung("Trang nào cũng phải đọc được trên chiếc điện thoại nhỏ nhất trong lớp.", "blockquote",
               "Lời thầy dặn được đánh dấu là trích dẫn")
    k.thuoc_muc("Lời thầy dặn", "blockquote", "Trích dẫn nằm trong mục Lời thầy dặn")
    k.it_nhat("hr", 1, "Có đường kẻ ngang tách phần ghi chú cuối trang")
    k.noi_dung("Cập nhật lần cuối: tháng 11 năm 2026.", "p", "Dòng ghi chú cuối trang là một đoạn văn")
    k.thu_tu_noi_dung(["Thư mục bài tập đã nộp", "Cập nhật lần cuối: tháng 11 năm 2026."], "Dòng ghi chú đứng cuối trang, sau mục Liên hệ")

# ----- Quy tắc chung, chặng nào cũng kiểm -----
k.nhom("Quy tắc chung (chặng nào cũng kiểm)")
k.dong_the()
k.long_nhau()
k.khong_dung()
k.moi_anh_va_lien_ket()
k.moi_bang()

dat = k.ket_luan(thoat=False)
if not nang_cao and toi < 5:
    print(f"Lệnh vừa chạy kiểm từ chặng 1 đến chặng {toi}. Còn {5 - toi} chặng có kiểm tự động (tới chặng 5).")
sys.exit(0 if dat else 1)
