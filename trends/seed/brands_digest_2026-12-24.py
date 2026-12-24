# Tuần 24/12/2026: Viglacera kế hoạch 2027; ACG mua lại cổ phần con, nợ vay tăng; emerging: Fotile (bếp), Poliform (tủ bếp/nội thất Ý).
import json
from datetime import date, timedelta
TODAY = "2026-12-24"
p = "trends/data/brands.json"; d = json.load(open(p, encoding="utf-8"))
d["updated"] = TODAY
B = {b["id"]: b for b in d["brands"]}
VG = [{"name": "Báo Pháp luật VN (Doanh nhân) 22/12/2026 – Viglacera đặt mục tiêu lãi 2.150 tỷ đồng năm 2027, tiếp tục tinh gọn bộ máy", "url": "https://doanhnhan.baophapluat.vn/viglacera-vgc-dat-muc-tieu-lai-2-150-ty-dong-nam-2027-tiep-tuc-tinh-gon-bo-may.html", "date": "2026-12-22"},
      {"name": "24hMoney 22/12/2026 – Viglacera đặt mục tiêu lợi nhuận 2027 thấp hơn 9 tháng đầu 2026", "url": "https://24hmoney.vn/news/viglacera-dat-muc-tieu-loi-nhuan-2027-thap-hon-9-thang-dau-2026-c2a2873339.html", "date": "2026-12-22"}]
B["viglacera"]["digest"] = {"date": TODAY,
 "text": "HĐQT Viglacera (nghị quyết 18/12) đề ra kế hoạch 2027 hợp nhất: doanh thu 16.330 tỷ đồng (+~7%), lợi nhuận trước thuế 2.150 tỷ đồng; 9 tháng 2026 đã đạt doanh thu ~11.531 tỷ và lợi nhuận trước thuế ~2.281 tỷ nhờ khu công nghiệp và vật liệu xây dựng. Công ty tiếp tục tinh gọn bộ máy (đóng chi nhánh Viện nghiên cứu, dừng ban quản lý dự án dây chuyền kính Low-E).",
 "impl": "Tài chính vững, tăng trưởng chủ yếu từ khu công nghiệp nên áp lực tăng giá gạch/sứ chưa rõ – GIẢ ĐỊNH có thể đàm phán giữ giá hợp đồng khung 2027; theo dõi việc dừng dự án kính Low-E nếu có gói kính tiết kiệm năng lượng.",
 "sources": VG}
B["an-cuong"]["digest"] = {"date": TODAY,
 "text": "Gỗ An Cường (ACG) được HĐQT thông qua nhận chuyển nhượng 12,6 triệu cổ phần An Cường Đồng Nai từ Chủ tịch, nâng sở hữu lên 90,6 triệu cp (75,5%); công ty con đang đầu tư nhà máy ~2.700 tỷ đồng tại KCN Becamex – Bình Phước. Vay nợ ngày 30/9/2026 là 2.492,4 tỷ đồng, tăng 97% so với đầu năm; kế hoạch doanh thu 2026 hạ xuống 4.811,9 tỷ đồng (−9,2%), lợi nhuận 550,2 tỷ đồng.",
 "impl": "Đòn bẩy tăng nhanh và kế hoạch bị hạ: tránh ứng trước lớn cho ván/gỗ công nghiệp, ưu tiên thanh toán theo tiến độ giao hàng và xem lại bảo lãnh bảo hành; nhà máy mới có thể mở thêm năng lực cung ứng 2027.",
 "sources": [{"name": "Báo Pháp luật VN (Doanh nhân) 17/12/2026 – Gỗ An Cường (ACG) sắp nhận chuyển nhượng 12,6 triệu cổ phần từ Chủ tịch", "url": "https://doanhnhan.baophapluat.vn/go-an-cuong-acg-sap-nhan-chuyen-nhuong-12-6-trieu-co-phan-tu-chu-tich-le-duc-nghia.html", "date": "2026-12-17"}]}
FT = {"name": "Dân trí 23/12/2026 – Thêm thương hiệu gia dụng thông minh vào thị trường Việt Nam (FOTILE)", "url": "https://dantri.com.vn/cong-nghe/them-thuong-hieu-gia-dung-thong-minh-vao-thi-truong-viet-nam-20261223175808994.htm", "date": "2026-12-23"}
PF = {"name": "MarketTimes 01/12/2026 – Poliform (Ý) vào Việt Nam, chọn EuroStyle làm nhà phân phối độc quyền", "url": "https://markettimes.vn/ong-lon-noi-that-y-co-mat-tai-90-quoc-gia-tien-vao-viet-nam-chon-doanh-nghiep-20-nam-tuoi-lam-nha-phan-phoi-doc-quyen-tham-vong-tiep-can-nhom-khach-thuong-luu-135037.html", "date": "2026-12-01"}
d["cats"]["ht.thiet-bi-bep"]["digest"] = {"date": TODAY,
 "text": "FOTILE công bố gia nhập thị trường VN ngày 23/12 với 4 sản phẩm cao cấp (rửa bát kết hợp chậu, hút mùi âm tủ, lò hấp nướng, bếp từ đôi âm), mức giá nhắc tới 30–43 triệu đồng; bài báo định vị so với Bosch, LG, Electrolux, Häfele, Samsung. Cùng với AEG (vào VN 8/2026), phân khúc bếp cao cấp có thêm áp lực cạnh tranh.",
 "impl": "Mời FOTILE và AEG chào giá gói bếp căn hộ cao cấp để tạo đối trọng với hãng châu Âu hiện hữu; yêu cầu dự án tham chiếu, bảo hành và phụ tùng tại VN trước khi đưa vào danh sách đấu thầu.",
 "sources": [FT]}
d["cats"]["ht.tu-bep"]["digest"] = {"date": TODAY,
 "text": "Poliform (Ý) mở showroom monobrand đầu tiên tại VN (Hà Nội, 28/11/2026) qua nhà phân phối độc quyền EuroStyle; danh mục gồm tủ bếp, tủ quần áo, nội thất âm tường, sofa.",
 "impl": "Có thể thêm vào danh sách tham khảo cho căn hộ/biệt thự hạng sang; quy mô phân phối còn nhỏ nên cần hỏi lead time nhập khẩu và khả năng đáp ứng số lượng lớn.",
 "sources": [PF]}
E_ = {e["id"]: e for e in d.get("emerging", [])}
def put(**e):
    if e["id"] in E_: e["first_seen"] = E_[e["id"]]["first_seen"]
    E_[e["id"]] = e
put(id="fotile", name="FOTILE", origin="Trung Quốc", note="Thiết bị bếp cao cấp; bài báo không nêu nhà phân phối", kws=["fotile"], query='"Fotile"',
    tax={"ht.thiet-bi-bep": "cao-cap"}, signal="vao-vn", first_seen=TODAY, date="2026-12-23",
    why="Công bố gia nhập thị trường VN ngày 23/12/2026 với 4 sản phẩm bếp cao cấp (máy rửa bát kết hợp chậu, hút mùi âm tủ, lò hấp nướng, bếp từ đôi âm); mức giá nhắc tới 30–43 triệu đồng.",
    impl="Theo dõi thêm: chưa rõ nhà phân phối, bảo hành và kênh dự án; khi có đầu mối thì mời chào giá gói bếp căn hộ cao cấp để so với Bosch/AEG/Häfele.",
    sources=[FT])
put(id="poliform", name="Poliform", origin="Ý", note="Phân phối độc quyền: EuroStyle", kws=["poliform"], query='"Poliform"',
    tax={"ht.tu-bep": "hang-sang"}, signal="vao-vn", first_seen=TODAY, date="2026-12-01",
    why="Mở showroom monobrand đầu tiên tại VN (26 Trần Hưng Đạo, Hà Nội, 28/11/2026); Poliform có mặt tại 90 quốc gia, 350 đại lý; EuroStyle có gần 20 năm kinh nghiệm, phân phối hơn 40 thương hiệu.",
    impl="Theo dõi cho phân khúc hạng sang (tủ bếp, tủ âm tường biệt thự/penthouse); chỉ mời chào giá khi có gói nội thất thiết kế riêng, cần kiểm tra lead time nhập khẩu.",
    sources=[PF])
d["emerging"] = list(E_.values())
c90 = (date.fromisoformat(TODAY) - timedelta(days=90)).isoformat()
d["emerging"] = [e for e in d["emerging"] if e["date"] >= c90]
c60 = (date.fromisoformat(TODAY) - timedelta(days=60)).isoformat()
for b in d["brands"]:
    if b.get("digest") and b["digest"]["date"] < c60: del b["digest"]
for v in d["cats"].values():
    if v.get("digest") and v["digest"]["date"] < c60: del v["digest"]
d["emerging"].sort(key=lambda e: e["date"], reverse=True)
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
