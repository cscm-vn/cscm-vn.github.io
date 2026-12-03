# Tuần 03/12/2026: Viglacera tái cơ cấu, Panasonic–BMS (DDC/VRF); không có hãng mới nổi đủ nguồn; dọn mục hết hạn.
import json
from datetime import date, timedelta
TODAY = "2026-12-03"
p = "trends/data/brands.json"; d = json.load(open(p, encoding="utf-8"))
d["updated"] = TODAY
B = {b["id"]: b for b in d["brands"]}
VT = {"name": "VietTimes 19/11/2026 – Viglacera tiếp tục đóng chi nhánh Đà Nẵng", "url": "https://viettimes.vn/cuoc-tai-co-cau-quy-mo-lon-tai-viglacera-tiep-tuc-dong-them-chi-nhanh-o-da-nang-post208635.html", "date": "2026-11-19"}
DN = {"name": "Báo Pháp luật – Doanh nhân 28/11/2026 – Viglacera đóng thêm chi nhánh Sứ Mỹ Xuân", "url": "https://doanhnhan.baophapluat.vn/viglacera-vgc-tiep-tuc-dong-mot-chi-nhanh-day-manh-tinh-gon-bo-may.html", "date": "2026-11-28"}
B["viglacera"]["digest"] = {"date": TODAY,
 "text": "Viglacera liên tục chấm dứt chi nhánh/đơn vị phụ thuộc: Đà Nẵng (thông báo 18–19/11), Xây dựng Viglacera (20/11), chi nhánh Sứ Mỹ Xuân (nghị quyết 26/11); trước đó đóng Công ty Sen vòi (18/09). 9 tháng/2026 sứ vệ sinh đạt 984 tỷ đồng (+26%), gạch ốp lát 3.075 tỷ (+12%), kính 2.109 tỷ (+49%).",
 "impl": "Sứ vệ sinh đang tăng nhưng đầu mối bán hàng/bảo hành theo chi nhánh thay đổi: xác nhận lại đầu mối giao hàng, bảo hành và tiến độ sứ Mỹ Xuân trước khi chốt hợp đồng khung.",
 "sources": [DN, VT]}
B["panasonic"]["digest"] = {"date": TODAY,
 "text": "Panasonic Việt Nam ký hợp tác chiến lược với BMS Corporation (đại diện Delta Controls tại VN, hơn 500 dự án) ngày 25/11/2026 để làm giải pháp DDC cho dự án HVAC Panasonic, giai đoạn đầu cho hệ DX-AHU kết hợp VRF. Trước đó đưa SANYO Comfort Series trở lại phân khúc giá dễ tiếp cận.",
 "impl": "Gói VRF + AHU Panasonic có thể chào kèm điều khiển DDC – yêu cầu nhà thầu làm rõ phạm vi DDC/BMS, giao thức tích hợp và bảo hành một đầu mối khi so với Daikin/Mitsubishi (GIẢ ĐỊNH đàm phán).",
 "sources": [{"name": "Tạp chí Công Thương 28/11/2026 – Panasonic và BMS Corporation hợp tác phát triển giải pháp DDC", "url": "https://tapchicongthuong.vn/panasonic-va-bms-corporation-hop-tac-phat-trien-giai-phap-dieu-khien-ddc-cho-he-thong-hvac-569833.htm", "date": "2026-11-28"}] + B["panasonic"]["digest"]["sources"]}
h = d["cats"]["mep.hvac"]["digest"]
d["cats"]["mep.hvac"]["digest"] = {"date": TODAY,
 "text": "Hãng Nhật – Hàn đẩy kênh dự án: Panasonic bắt tay BMS Corporation làm DDC cho VRF/DX-AHU (25/11), kèm SANYO Comfort Series cho phân khúc giá dễ tiếp cận; Samsung xây năng lực tư vấn – thiết kế; Haier mua Ferroli ASEAN (nhà máy Thạch Thất).",
 "impl": h["impl"] + " Với gói VRF, hỏi thêm báo giá DDC/BMS đi kèm để so tổng chi phí.",
 "sources": [B["panasonic"]["digest"]["sources"][0]] + h["sources"]}
g = d["cats"]["ht.gach-da"]["digest"]
d["cats"]["ht.gach-da"]["digest"] = {"date": TODAY,
 "text": "Viglacera hồi phục mạnh (gạch ốp lát 9 tháng +12%) nhưng đang đóng hàng loạt chi nhánh để tinh gọn bộ máy; Taicera vẫn lỗ lũy kế hơn 234 tỷ đồng.",
 "impl": g["impl"] + " Với Viglacera, làm rõ đầu mối bán hàng khu vực sau khi đóng chi nhánh.",
 "sources": [DN] + g["sources"]}
cut = (date.fromisoformat(TODAY) - timedelta(days=90)).isoformat()
d["emerging"] = [e for e in d.get("emerging", []) if e["date"] >= cut]
c60 = (date.fromisoformat(TODAY) - timedelta(days=60)).isoformat()
for b in d["brands"]:
    if b.get("digest") and b["digest"]["date"] < c60: del b["digest"]
for v in d["cats"].values():
    if v.get("digest") and v["digest"]["date"] < c60: del v["digest"]
d["emerging"].sort(key=lambda e: e["date"], reverse=True)
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
