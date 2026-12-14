# Rà soát thứ Hai 14/12/2026: vá trends/data/scm.json (tiếp nối scm_2026-12-07.py).
# Không đổi signal/trend. Cập nhật: thép (giá VN 11/12 vẫn đi ngang; SHFE 3.057, quặng Đại Liên 669,5 NDT, SGX 89,15 USD; ING dự báo dư cung quặng 2027),
# cáp điện (đồng LME 3 tháng 12.055 USD/tấn ngày 11/12, đáy 2 tuần). Cước: SCFI 4/12 = 3.606,44 (+1,03%), tuyến Đông Nam Á 1.240 USD/TEU.
# Xi măng, cát đá, CBPG, nhôm, thiết bị: không có tin mới kiểm chứng được trong tuần.
import json, unicodedata
N = lambda s: unicodedata.normalize("NFC", s)
p = "trends/data/scm.json"; d = json.load(open(p, encoding="utf-8"))
d["updated"] = "2026-12-14"
d["freight"]["text"] = N("Rà soát 14/12: SCFI 4/12 = 3.606,44 điểm (+36,90; +1,03% tuần), tuần tăng thứ hai liên tiếp; tuyến Viễn Đông → Đông Nam Á 1.240 USD/TEU (+32; +2,65%) (27/11: 1.208). Chưa có bảng cước Shanghai → Hải Phòng/TP.HCM mới hơn 27/11 và chưa có SCFI sau 4/12 kiểm chứng được – các số 20GP/40HQ dưới đây vẫn là tham chiếu cũ; cước Đông Nam Á nhích lên nên cần chốt booking sớm trước Tết (kỳ nghỉ Xuân TQ 5–13/2/2027). Số liệu 07/12 và 30/11: ") + d["freight"]["text"].split("Rà soát 07/12: ",1)[-1].split("giữ số liệu 30/11 dưới đây làm tham chiếu. ",1)[-1]
d["freight"]["source"]["name"] = N("Rateseek – Shanghai → Hải Phòng/TP.HCM FCL (cập nhật 27/11/2026; rà soát 14/12, chưa có bảng mới); SCFI 4/12 qua BigGo Finance (5/12); Brent qua CNBC 27/11")
C = {c["id"]: c for c in d["categories"]}
def add(lst, s):
    s = N(s)
    if s not in lst: lst.insert(0, s)
def src(c, name, url, date):
    if all(x["url"] != url for x in c["sources"]): c["sources"].insert(0, dict(name=N(name), url=url, date=date))

# Thép
c = C["thep"]
c["headline"] = N("VN tự chủ thép cây; giá nội địa vẫn đi ngang (11/12: Hòa Phát CB240 14.920, D10 CB300 14.210 đ/kg), quặng Đại Liên 669,5 NDT/tấn và SGX 89,15 USD/tấn, thép cây SHFE 3.057 NDT/tấn; ING dự báo dư cung quặng đường biển 2027 gấp đôi 2026 → áp lực giá nguyên liệu giảm về trung hạn, chưa có tín hiệu tăng giá thép nội địa.")
add(c["supply"], "Giá thép VN 11/12 không đổi: Hòa Phát CB240 14.920, D10 CB300 14.210 (Bắc/Trung), D10 CB300 miền Nam 14.720; Việt Ý CB240 14.750, D10 13.940; Việt Đức Trung CB240 15.150 đ/kg (SteelOnline qua Doanh nghiệp & Hội nhập 11/12)")
add(c["demand"], "TQ: thép cây SHFE kỳ hạn 01/2027 đóng 3.057 NDT/tấn ngày 10/12 (−5, −0,16%); quặng Đại Liên 669,5 NDT/tấn (+2); SGX 89,15 USD/tấn (−0,9); Nanhua: quặng đi ngang hẹp do tồn kho cảng; ING (9/12): dư cung quặng đường biển ~23 triệu tấn năm 2027 (gấp đôi 2026), giá TB 2027 ~90 USD/tấn so với ~98 USD/tấn năm 2026")
src(c, "Doanh nghiệp & Hội nhập 11/12/2026 – giá thép hôm nay", "https://doanhnghiephoinhap.vn/gia-thep-hom-nay-11122026-thep-giam-quang-sat-trai-chieu-156364.html", "2026-12-11")

# Cáp điện – đồng
c = C["cap-dien"]
c["headline"] = N("Đồng LME giảm mạnh: tháng 11/2026 −15% (mạnh nhất 15 năm); kỳ hạn 3 tháng chạm đáy 2 tuần 12.055 USD/tấn ngày 11/12 (trong phiên xuống 11.913) – thấp hơn đỉnh tháng 9 (14.875) khoảng 19% → có cơ sở đòi NCC cáp giảm giá/neo giá theo LME; tồn kho tại TQ tăng, nhu cầu AI và lãi suất Mỹ là lực kéo xuống.")
add(c["supply"], "Đồng LME 3 tháng giảm 0,5% còn 12.055 USD/tấn phiên chính thức 11/12, thấp nhất 2 tuần (trong phiên chạm 11.913); lý do: lo ngại nhu cầu cho AI, lãi suất Mỹ tăng, tồn kho tại TQ tăng (Reuters qua Wisevoter, 13/12)")
src(c, "Wisevoter/Reuters 13/12/2026 – đồng xuống đáy 2 tuần tại LME", "https://wisevoter.com/world/2026/12/13/copper-two-week-low-london-metal-exchange", "2026-12-13")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
