# Tuần 10/12/2026: Eurowindow – Techcombank/Masterise (Gia Bình); không có hãng mới nổi đủ nguồn; dọn mục hết hạn.
import json
from datetime import date, timedelta
TODAY = "2026-12-10"
p = "trends/data/brands.json"; d = json.load(open(p, encoding="utf-8"))
d["updated"] = TODAY
B = {b["id"]: b for b in d["brands"]}
S1 = {"name": "Thị trường Tài chính Tiền tệ 08/12/2026 – Techcombank duyệt hạn mức tín dụng 1.300 tỷ đồng cho Eurowindow, hợp tác với Masterise tại dự án sân bay Gia Bình", "url": "https://thitruongtaichinhtiente.vn/techcombank-duyet-han-muc-tin-dung-1-300-ty-dong-cho-eurowindow-hop-tac-voi-masterise-tai-du-an-san-bay-gia-binh-87586.html", "date": "2026-12-08"}
S2 = {"name": "Tin nhanh chứng khoán 08/12/2026 – Techcombank hợp tác với Masterise bao thanh toán cho nhà thầu sân bay Gia Bình", "url": "https://www.tinnhanhchungkhoan.vn/techcombank-tcb-hop-tac-voi-masterise-bao-thanh-toan-cho-nha-thau-san-bay-gia-binh-post402822.html", "date": "2026-12-08"}
B["eurowindow"]["digest"] = {"date": TODAY,
 "text": "Techcombank duyệt (nghị quyết 07/12/2026) nâng hạn mức tín dụng cho Eurowindow từ 800 lên 1.300 tỷ đồng: 550 tỷ vốn lưu động + 250 tỷ cho vay theo hợp đồng đầu ra, kỳ hạn tối đa 12 tháng, lãi suất dự kiến 11%/năm. Cùng ngày, Techcombank duyệt chương trình bao thanh toán nhà cung cấp cho nhà thầu dự án sân bay Gia Bình với CTCP Hạ tầng hàng không Masterise (36 tháng).",
 "impl": "Eurowindow có thêm dư địa vốn lưu động để nhận gói cửa lớn; đồng thời chương trình bao thanh toán cho nhà thầu Gia Bình là công cụ giúp nhà cung cấp dự án nhận tiền sớm – cân nhắc dùng làm điều kiện đàm phán tiến độ/giá (GIẢ ĐỊNH: phí bao thanh toán do nhà cung cấp chịu).",
 "sources": [S1, S2]}
if "ht.cua" in d["cats"]:
    d["cats"]["ht.cua"]["digest"] = {"date": TODAY,
     "text": "Eurowindow được Techcombank nâng hạn mức tín dụng lên 1.300 tỷ đồng (08/12), sức khỏe tài chính hỗ trợ năng lực nhận gói cửa lớn; Techcombank cũng triển khai bao thanh toán cho nhà thầu sân bay Gia Bình cùng Masterise.",
     "impl": "Khi mời thầu gói cửa nhôm kính, có thể so thêm điều kiện thanh toán qua bao thanh toán; vẫn yêu cầu bảo lãnh thực hiện hợp đồng.",
     "sources": [S1, S2]}
cut = (date.fromisoformat(TODAY) - timedelta(days=90)).isoformat()
d["emerging"] = [e for e in d.get("emerging", []) if e["date"] >= cut]
c60 = (date.fromisoformat(TODAY) - timedelta(days=60)).isoformat()
for b in d["brands"]:
    if b.get("digest") and b["digest"]["date"] < c60: del b["digest"]
for v in d["cats"].values():
    if v.get("digest") and v["digest"]["date"] < c60: del v["digest"]
d["emerging"].sort(key=lambda e: e["date"], reverse=True)
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
