# Rà soát thứ Hai 07/12/2026: vá trends/data/scm.json (tiếp nối scm_2026-11-30.py).
# Không đổi signal/trend. Cập nhật: thép (giá VN giữ nguyên, quặng Đại Liên hồi lên 674 NDT/tấn), cáp điện (đồng LME T11 −15%, 12.050 USD ngày 4/12, tồn kho LME 352.275 t),
# nhôm/kính (LME 3 tháng 2.831,5–2.842,5 USD/tấn đầu T12). Cước: chưa có bảng mới. Xi măng, CBPG: không có tin mới sau 30/11 trong nguồn đã mở.
import json, unicodedata
N = lambda s: unicodedata.normalize("NFC", s)
p = "trends/data/scm.json"; d = json.load(open(p, encoding="utf-8"))
d["updated"] = "2026-12-07"
d["freight"]["text"] = N("Rà soát 07/12: chưa có bảng cước mới (SCFI 4/12 chưa kiểm chứng được qua nguồn đã mở) – giữ số liệu 30/11 dưới đây làm tham chiếu. ") + d["freight"]["text"]
d["freight"]["source"]["name"] = N("Rateseek – Shanghai → Hải Phòng/TP.HCM FCL (cập nhật 27/11/2026; rà soát 07/12, chưa có bảng mới); SCFI 27/11 qua Liberty Times; Brent qua CNBC 27/11")
C = {c["id"]: c for c in d["categories"]}
def add(lst, s):
    s = N(s)
    if s not in lst: lst.insert(0, s)
def src(c, name, url, date):
    if all(x["url"] != url for x in c["sources"]): c["sources"].insert(0, dict(name=N(name), url=url, date=date))

# Thép
c = C["thep"]
c["headline"] = N("VN tự chủ thép cây; giá nội địa giữ nguyên (4/12: Hòa Phát CB240 14.920, D10 CB300 14.210 đ/kg) trong khi quặng sắt Đại Liên hồi nhẹ lên 674 NDT/tấn (Singapore 91,1 USD/tấn) và thép cây SHFE ~3.079 NDT/tấn → thị trường đi ngang, chưa có tín hiệu tăng giá.")
add(c["supply"], "Giá thép VN 4/12 không đổi: Hòa Phát CB240 14.920, D10 CB300 14.210; Việt Ý CB240 14.750, CB300 13.940; Pomina và VJS (Bắc) CB240 14.850; Kyoei và VAS (Trung) CB240 15.050 đ/kg (Thương hiệu & Công luận 4/12)")
add(c["demand"], "TQ 3/12: thép cây SHFE kỳ hạn 01/2027 đóng 3.079 NDT/tấn (+3, +0,1%); quặng Đại Liên 674 NDT/tấn (+0,37%), Singapore 91,1 USD/tấn; lò cao ổn định 2,33 triệu tấn/ngày (SMM 2/12); tồn kho quặng Fortescue tại cảng TQ 16,94 triệu tấn (1/12, cao nhất từ 1/2019); phôi Đường Sơn xuất xưởng 2.850 NDT/tấn")
src(c, "Thương hiệu & Công luận 4/12/2026 – giá thép hôm nay", "https://thuonghieucongluan.com.vn/gia-thep-hom-nay-4-12-quang-sat-tiep-tuc-di-len-a344258.html", "2026-12-04")

# Cáp điện – đồng
c = C["cap-dien"]
c["headline"] = N("Đồng LME giảm mạnh: tháng 11/2026 −15% (mạnh nhất 15 năm); kỳ hạn 3 tháng 12.050 USD/tấn ngày 4/12 (−3% trong ngày) sau nhịp hồi 12.378,5 (2/12) – thấp hơn đỉnh tháng 9 (14.875) khoảng 19%; tồn kho LME 352.275 tấn (cao nhất từ 6/2026) → có cơ sở đòi NCC cáp giảm giá, nhưng phí Yangshan 400 USD/tấn cho thấy hàng thực tại TQ vẫn chặt.")
add(c["supply"], "Đồng LME 3 tháng: 12.274,5 USD/tấn (1/12, +1,4%), 12.378,5 (2/12, +0,9%), 12.050 (4/12, −3%); tồn kho LME 352.275 tấn (1/12, cao nhất từ 6/2026), phí Yangshan 400–405 USD/tấn (so với 138 cách 6 tuần); nguyên nhân giảm: USD gần đỉnh 20–21 tháng, cổ phiếu AI/data center suy yếu, kỳ vọng Fed thận trọng trước kỳ họp 9/12 (Kitco/Reuters 1/12, ScrapMonster 3/12, InvestingCube 4/12)")
src(c, "InvestingCube 4/12/2026 – đồng giảm 3% xuống 12.050 USD", "https://www.investingcube.com/commodities/copper-prices-slump-amid-renewed-dollar-strength-ai-concerns/", "2026-12-04")
src(c, "ScrapMonster/Reuters 3/12/2026 – đồng hồi phục (2/12)", "https://www.scrapmonster.com/news/copper/copper-rebounds-as-investors-remain-cautious-2026-12-3/100626", "2026-12-03")
src(c, "Kitco/Reuters 1/12/2026 – đồng bật lại sau tháng giảm mạnh nhất 15 năm", "https://www.kitco.com/news/off-the-wire/2026-12-01/copper-price-bounces-after-worst-monthly-loss-15-years-stocks-gain", "2026-12-01")

# Nhôm/kính
c = C["nhom-kinh"]
add(c["supply"], "Nhôm LME 3 tháng 2.831,5 USD/tấn (1/12, +1,5%) và 2.842,5 (2/12, +0,4%) – đi ngang quanh mức cuối tháng 11 (Kitco/Reuters 1/12, ScrapMonster 3/12)")
src(c, "Kitco/Reuters 1/12/2026 – kim loại LME", "https://www.kitco.com/news/off-the-wire/2026-12-01/copper-price-bounces-after-worst-monthly-loss-15-years-stocks-gain", "2026-12-01")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
