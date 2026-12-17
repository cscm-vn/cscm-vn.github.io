# Tuần 17/12/2026: Jotun 30 năm tại VN; không có hãng mới nổi đủ nguồn (đã mở) trong 90 ngày; dọn digest/emerging hết hạn.
import json
from datetime import date, timedelta
TODAY = "2026-12-17"
p = "trends/data/brands.json"; d = json.load(open(p, encoding="utf-8"))
d["updated"] = TODAY
B = {b["id"]: b for b in d["brands"]}
S = {"name": "BrandsVietnam – Jotun kỷ niệm 30 năm tại Việt Nam", "url": "https://www.brandsvietnam.com/congdong/topic/jotun-ky-niem-30-nam-tai-viet-nam", "date": "2026-12-11"}
B["jotun"]["digest"] = {"date": TODAY,
 "text": "Jotun kỷ niệm 30 năm tại Việt Nam (thành lập công ty 1996, nhà máy đầu tiên tại Bình Dương vận hành từ 1997, vào sơn bột năm 2002) và tự nhận dẫn đầu thị phần sơn trang trí, hàng hải, công nghiệp; truyền thông cùng đợt ra mắt bộ màu 2027.",
 "impl": "Dịp kỷ niệm thường đi kèm chương trình ưu đãi kênh dự án – có thể dùng để thương lượng chiết khấu/bảo hành hệ sơn cho gói hoàn thiện cuối năm; số liệu thị phần là tự công bố, cần đối chiếu khi đánh giá.",
 "sources": [S]}
c90 = (date.fromisoformat(TODAY) - timedelta(days=90)).isoformat()
d["emerging"] = [e for e in d.get("emerging", []) if e["date"] >= c90]
c60 = (date.fromisoformat(TODAY) - timedelta(days=60)).isoformat()
for b in d["brands"]:
    if b.get("digest") and b["digest"]["date"] < c60: del b["digest"]
for v in d["cats"].values():
    if v.get("digest") and v["digest"]["date"] < c60: del v["digest"]
d["emerging"].sort(key=lambda e: e["date"], reverse=True)
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
