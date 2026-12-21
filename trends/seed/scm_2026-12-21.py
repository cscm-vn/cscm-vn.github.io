# Rà soát thứ Hai 21/12/2026: vá trends/data/scm.json (tiếp nối scm_2026-12-14.py).
# Không đổi signal/trend. Cập nhật: cáp điện (đồng LME cash 18/12 = 11.866 USD/tấn), nhôm-kính (nhôm LME 14/12 và 18/12).
# Thép, xi măng, cát đá, CBPG, thiết bị, cước: không có nguồn 2026 kiểm chứng được trong tuần (bài thép tìm được là của 2025 nên bỏ).
import json, unicodedata
N = lambda s: unicodedata.normalize("NFC", s)
p = "trends/data/scm.json"; d = json.load(open(p, encoding="utf-8"))
d["updated"] = "2026-12-21"
d["freight"]["text"] = N("Rà soát 21/12: chưa có bảng cước Shanghai → Hải Phòng/TP.HCM hoặc SCFI mới hơn 4/12 kiểm chứng được; giữ số liệu cũ, vẫn nên chốt booking hàng TQ về trước Tết (kỳ nghỉ Xuân TQ 5–13/2/2027). Số liệu 14/12: ") + d["freight"]["text"]
d["freight"]["source"]["name"] = N("Rateseek – Shanghai → Hải Phòng/TP.HCM FCL (cập nhật 27/11/2026; rà soát 21/12, chưa có bảng mới); SCFI 4/12 qua BigGo Finance (5/12); Brent qua CNBC 27/11")
C = {c["id"]: c for c in d["categories"]}
def add(lst, s):
    s = N(s)
    if s not in lst: lst.insert(0, s)
def src(c, name, url, date):
    if all(x["url"] != url for x in c["sources"]): c["sources"].insert(0, dict(name=N(name), url=url, date=date))

c = C["cap-dien"]
add(c["supply"], "Đồng LME giá chính thức giao ngay 18/12: 11.866 USD/tấn (−26,5; −0,22% so với 17/12); trong 30 phiên 6/11–18/12 thấp nhất 11.510,5, cao nhất 14.030, TB 12.015,46 USD/tấn → giá đang ở vùng đáy của biên độ, thuận lợi để đòi NCC cáp neo giá theo LME (MeltValue)")
src(c, "MeltValue 18/12/2026 – giá chính thức LME", "https://meltvalue.com/lme-prices-on/2026-12-18", "2026-12-18")

c = C["nhom-kinh"]
add(c["supply"], "Nhôm LME giá chính thức giao ngay 18/12: 2.925 USD/tấn (+52,5; +1,83% so với 17/12); 30 phiên 6/11–18/12: thấp 2.770, cao 3.332, TB 2.948,71 USD/tấn (MeltValue)")
add(c["supply"], "Nhôm LME 14/12: giao ngay (chào bán) 3.071 USD/tấn (+3,23% so với 11/12), kỳ hạn 3 tháng 2.714,5 USD/tấn (−1,54%) – chênh giá giao ngay/kỳ hạn vẫn rất lớn; tồn kho mở 209.425 tấn (−575), cancelled warrants 10.950 tấn (AlCircle 15/12)")
src(c, "MeltValue 18/12/2026 – giá chính thức LME", "https://meltvalue.com/lme-prices-on/2026-12-18", "2026-12-18")
src(c, "AlCircle 15/12/2026 – nhôm LME 14/12, tồn kho 209.425 tấn", "https://www.alcircle.com/news/lme-aluminium-cash-offer-price-rises-3-2-to-3-071-t-as-opening-stocks-fall-to-209-425t-122353", "2026-12-15")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
