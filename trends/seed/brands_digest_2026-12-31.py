# Tuần 31/12/2026: Bosch (phản ánh rỉ vỏ máy rửa bát), LS-VINA (trúng thầu cáp ngầm 110kV); emerging giữ nguyên.
import json
from datetime import date, timedelta
TODAY = "2026-12-31"
p = "trends/data/brands.json"; d = json.load(open(p, encoding="utf-8"))
d["updated"] = TODAY
B = {b["id"]: b for b in d["brands"]}
B["bosch"]["digest"] = {"date": TODAY,
 "text": "VOV (24/12/2026) ghi nhận nhiều phản ánh người dùng về vỏ ngoài máy rửa bát Bosch (Serie 6/8, giá niêm yết khoảng 22,99–65,99 triệu đồng tại một đại lý) bị rỉ sau vài tháng sử dụng; một trường hợp bị trung tâm bảo hành từ chối. Bài chỉ dựa trên phản ánh mạng xã hội, chưa có kiểm định hay phản hồi chính thức từ BSH Việt Nam.",
 "impl": "Với gói bếp căn hộ cao cấp dùng máy rửa bát Bosch: yêu cầu BSH xác nhận bằng văn bản phạm vi bảo hành lớp vỏ/chống ăn mòn và quy trình xử lý lỗi cho dự án; GIẢ ĐỊNH đây là điểm đàm phán điều khoản bảo hành, chưa phải lý do loại hãng.",
 "sources": [{"name": "VOV 24/12/2026 – Máy rửa bát Bosch, người dùng phản ánh rỉ sét vỏ sau thời gian ngắn sử dụng", "url": "https://vov.vn/thi-truong/may-rua-bat-bosch-nguoi-dung-phan-anh-ri-set-vo-sau-thoi-gian-ngan-su-dung-post1800779.vov", "date": "2026-12-24"}]}
B["ls-vina"]["digest"] = {"date": TODAY,
 "text": "LS-VINA trúng gói thầu số 21-2026 cung cấp cáp ngầm cho lộ ra TBA 110kV Xuân Hồng (bên mời thầu: Ban QLDA lưới điện phân phối TP.HCM, thuộc EVNHCMC) với giá 64,513 tỷ đồng, thấp hơn giá gói thầu 71,372 tỷ đồng khoảng 9,61%. Bốn nhà thầu còn lại chào 65,166–68,310 tỷ đồng (Cadivi, Thịnh Phát, Hanaka, Đại Long).",
 "impl": "Chênh giá giữa 5 nhà thầu cáp chỉ khoảng 6% và giá trúng thấp hơn giá gói ~9,6%: có cơ sở để ép giá/chiết khấu khối lượng khi chào giá cáp ngầm cho dự án; mời cả nhóm này vào danh sách bidder.",
 "sources": [{"name": "Báo Đấu thầu 28/12/2026 – LS-VINA trúng gói thầu cung cấp cáp ngầm TBA 110kV Xuân Hồng 71,372 tỷ đồng", "url": "https://baodauthau.vn/cap-dien-va-he-thong-ls-vina-trung-goi-thau-cung-cap-cap-ngam-tba-110kv-xuan-hong-71372-ty-dong-post216671.html", "date": "2026-12-28"}]}
d["cats"]["mep.cap-dien"]["digest"] = {"date": TODAY,
 "text": "Gói thầu cáp ngầm TBA 110kV Xuân Hồng (EVNHCMC) có 5 nhà thầu nội/ngoại tham gia, giá chào sát nhau (65,166–68,310 tỷ đồng) và đều thấp hơn giá gói thầu 71,372 tỷ đồng; LS-VINA thắng với 64,513 tỷ đồng.",
 "impl": "Cạnh tranh giá cáp trong nước đang gay gắt: dùng mức giảm ~9,6% so với giá gói thầu làm tham chiếu đàm phán (GIẢ ĐỊNH áp dụng được cho cáp trung/cao thế, không tự suy ra cho cáp hạ thế).",
 "sources": B["ls-vina"]["digest"]["sources"]}
d["cats"]["ht.thiet-bi-bep"]["digest"]["sources"] = d["cats"]["ht.thiet-bi-bep"]["digest"]["sources"]
c60 = (date.fromisoformat(TODAY) - timedelta(days=60)).isoformat()
for b in d["brands"]:
    if b.get("digest") and b["digest"]["date"] < c60: del b["digest"]
for v in d["cats"].values():
    if v.get("digest") and v["digest"]["date"] < c60: del v["digest"]
c90 = (date.fromisoformat(TODAY) - timedelta(days=90)).isoformat()
d["emerging"] = [e for e in d.get("emerging", []) if e["date"] >= c90]
d["emerging"].sort(key=lambda e: e["date"], reverse=True)
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
