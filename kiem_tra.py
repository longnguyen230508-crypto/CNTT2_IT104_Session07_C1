"""Bài C4 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, BonPhia, DoDai, MoTa
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C4")
k.bo_khung(tieu_de="Lịch tàu ra Đảo Cát")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.lien_ket_trong_trang()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s07()
k.border_box_dau_tep()
k.absolute_dan_trang()
k.nhom("Nhãn ở góc thẻ chuyến tàu")
k.quy_tac(".trip", {"position": "relative"}, "Thẻ chuyến tàu làm điểm tựa (position: relative)")
k.khong_quy_tac(".trip", "top", "Thẻ làm điểm tựa không bị dời (không có tọa độ)", "Điểm tựa chỉ cần position: relative, không cần tọa độ.")
k.quy_tac(".seat-tag", {"position": "absolute", "top": DoDai("0.75rem"), "right": DoDai("0.75rem"), "margin": BonPhia("0")},
          "Nhãn Còn ít chỗ: tuyệt đối, cách viền trên và viền phải 0.75rem, bỏ lề mặc định")
k.diem_tua(".seat-tag", ".trip", "Điểm tựa của mỗi nhãn là chính thẻ chuyến tàu chứa nó", so=2)
k.nhom("Phần đầu trang dính")
k.quy_tac("header", {"position": "sticky", "top": DoDai("0")}, "Phần đầu trang dính ở mép trên khi cuộn")
k.quy_tac("header", {"z-index": MoTa(lambda g: g.strip().lstrip("-").isdigit() and 1 <= int(g) <= 100, "một số nguyên từ 1 đến 100")},
          "Phần đầu trang có thứ tự lớp nhỏ, đủ nằm trên các thẻ")
k.ket_luan()
