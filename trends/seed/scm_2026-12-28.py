# Rà soát thứ Hai 28/12/2026: vá trends/data/scm.json, forecast/drivers.json, trends/data/landed-cost.json.
# Chạy từ thư mục gốc repo. Mọi số liệu mới đều có nguồn đã mở và kiểm chứng.
import json, unicodedata

def load(p): return json.load(open(p, encoding="utf-8"))
def save(p, d, indent=1):
    with open(p, "w", encoding="utf-8") as f:
        f.write(unicodedata.normalize("NFC", json.dumps(d, ensure_ascii=False, indent=indent)))

U = {
 "vnsteel": ("Thương trường 27/12/2026 – giá thép nội địa ổn định", "https://thuongtruong.com.vn/news/gia-kim-loai-hom-nay-2712-vang-di-ngang-bac-neo-cao-quang-sat-chiu-suc-ep-173830.html", "2026-12-27"),
 "cnsteel": ("Mysteel 27/12/2026 – thép Trung Quốc tuần 21–25/12", "https://gc.mysteel.com/a/26122614/3ED06DF779B161B7.html", "2026-12-27"),
 "handan": ("Mysteel 27/12/2026 – Hàm Đan cảnh báo ô nhiễm", "https://news.mysteel.com/a/26122614/3ED06DF779B161B7.html", "2026-12-27"),
 "cement": ("Thương hiệu & Công luận 27/12/2026 – xi măng tăng giá từ đầu năm 2027", "https://thuonghieucongluan.com.vn/thi-truong-xi-mang-don-dot-tang-gia-moi-tu-dau-nam-2027-a346555.html", "2026-12-27"),
 "cemexp": ("DNTT 27/12/2026 – xuất khẩu xi măng và clinker giảm", "https://doanhnghieptiepthi.vn/xuat-khau-xi-mang-va-clinker-giam-ca-san-luong-va-kim-ngach-161261226130954696.htm", "2026-12-27"),
 "sand": ("Thương trường 24/12/2026 – vật liệu xây dựng cuối năm", "https://thuongtruong.com.vn/news/vat-lieu-xay-dung-cuoi-nam-thep-tang-gia-cat-neo-cao-xi-mang-ruc-rich-tang-173697.html", "2026-12-24"),
 "cu": ("Westmetall – LME đồng 23/12/2026", "https://www.westmetall.com/en/markdaten.php?action=table&field=LME_Cu_cash&year=2026", "2026-12-23"),
 "al": ("Westmetall – LME nhôm 23/12/2026", "https://www.westmetall.com/en/markdaten.php?action=table&field=LME_Al_cash&year=2026", "2026-12-23"),
 "yunnan": ("觀點網 27/12/2026 – nhà máy nhôm Vân Nam dừng sản xuất", "https://www.guandian.hk/article/20261227/10107891.html", "2026-12-27"),
 "cu2027": ("东方财富网 28/12/2026 (giờ Trung Quốc) – triển vọng kim loại màu 2027", "https://finance.eastmoney.com/a/202612283965314432.html", "2026-12-27"),
 "pvc": ("隆众资讯 25/12/2026 – PVC Trung Quốc", "https://www.oilchem.net/26-1225-15-a142fbe15d8c39de.html", "2026-12-25"),
 "pe": ("Trading Economics – PE 25/12/2026", "https://tradingeconomics.com/commodity/polyethylene", "2026-12-25"),
 "pp": ("Trading Economics – PP 25/12/2026", "https://tradingeconomics.com/commodity/polypropylene", "2026-12-25"),
 "pucte": ("Trading Economics – PVC 25/12/2026", "https://tradingeconomics.com/commodity/polyvinyl", "2026-12-25"),
 "oil": ("Oklahoma Energy Today 27/12/2026 – giá dầu phiên 24/12", "https://okenergytoday.com/2026/12/oil-held-steady-for-christmas/", "2026-12-27"),
 "coal": ("百年建筑网 25/12/2026 – than Tần Hoàng Đảo", "https://www.100njz.com/a/26122417/1E46AE33097288D1.html", "2026-12-25"),
 "re": ("VnExpress 28/12/2026 – nhịp điều chỉnh bất động sản", "https://vnexpress.net/nhip-dieu-chinh-bat-dong-san-lan-nay-khac-gi-truoc-5159691.html", "2026-12-28"),
 "scfi": ("东方财富网 26/12/2026 – SCFI 25/12", "https://finance.eastmoney.com/a/202612263964901739.html", "2026-12-26"),
 "ftnn": ("FTNN 26/12/2026 – SCFI tăng 5 tuần liên tiếp", "https://www.ftnn.com.tw/news/608559", "2026-12-26"),
 "hp": ("Rateseek – Shanghai → Hải Phòng (15/12/2026)", "https://www.rateseek.cn/en/fcl/cnsha-vnhph", "2026-12-15"),
 "hcm": ("Rateseek – Shanghai → TP.HCM (15/12/2026)", "https://www.rateseek.cn/en/fcl/cnsha-vnsgn", "2026-12-15"),
 "south": ("Rateseek – các tuyến Trung Quốc → Việt Nam (21/12/2026)", "https://www.rateseek.cn/en/fcl/cnshenzhen-vnhph", "2026-12-21"),
 "cer": ("中国陶瓷网 25/12/2026 – vật liệu xây dựng Trung Quốc tháng 12", "https://www.ceramicschina.com/PG_ViewNews_139903.html", "2026-12-25"),
 "lift": ("CafeF 28/12/2026 – sự cố thang máy tại Vũng Tàu", "https://cafef.vn/nguyen-nhan-thang-may-khach-san-o-vung-tau-roi-tu-do-khien-nhieu-nguoi-bi-thuong-188261228000430083.chn", "2026-12-28"),
 "furn": ("网易家居 27/12/2026 – triển lãm nội thất Quảng Châu 2027", "https://www.163.com/home/article/LF56JU8A001081GV.html", "2026-12-27"),
 "fly": ("Nhân Dân 26/12/2026 – vật liệu từ tro xỉ của Sông Đà Cao Cường", "https://nhandan.vn/khi-cong-nghe-viet-bien-ganh-nang-moi-truong-thanh-vat-lieu-xay-dung-tieu-chuan-quoc-te-post1013231.html", "2026-12-26"),
}
U["handan"] = ("Mysteel 27/12/2026 – Hàm Đan cảnh báo ô nhiễm", "https://news.mysteel.com/a/26122719/B97E5E6C575DCB49.html", "2026-12-27")

# ---------- SCM ----------
p = "trends/data/scm.json"; d = load(p)
d["updated"] = "2026-12-28"
C = {c["id"]: c for c in d["categories"]}
def add(c, field, s):
    if s not in C[c][field]: C[c][field].insert(0, s)
def src(c, *keys):
    for k in reversed(keys):
        n, u, dt = U[k]
        C[c]["sources"] = [x for x in C[c]["sources"] if x["url"] != u]
        C[c]["sources"].insert(0, dict(name=n, url=u, date=dt))
def put(c, **kw): C[c].update(kw)

put("thep", signal="can-bang", trend="up",
 headline="Thép nội địa tăng từ 23/12 và giữ nguyên đến 27/12: Hòa Phát CB240 15.220 đ/kg, D10 CB300 15.120 đ/kg (27/12). Trung Quốc đi ngược chiều: thép cây bình quân tuần 21–25/12 là 3.204 NDT/tấn (−0,50%), tồn kho tăng trở lại; Mysteel dự báo tuần tới dao động ở vùng thấp.",
 rec_detail="Mua thép cây từ nhà máy VN (giá giao tận công trình, không rủi ro phòng vệ thương mại). 28/12: dùng giá thép Trung Quốc đang yếu để đàm phán lại mức tăng nội địa từ 23/12; chia đợt mua, yêu cầu chiết khấu theo khối lượng Q1/2027 và giữ đơn giá cố định 30–60 ngày. Với thép nhập khẩu, kiểm tra mã HS, thuế chống bán phá giá và cộng đủ cước trước khi so sánh.",
 timing="28/12: chưa mua gom toàn bộ khối lượng 2027; chốt từng phần theo tiến độ, theo dõi tồn kho thép Trung Quốc và giá niêm yết nội địa hằng tuần.")
add("thep","supply","VN 27/12: Hòa Phát CB240 15.220, D10 CB300 15.120 đ/kg; Việt Ý miền Bắc CB240 15.150, D10 CB300 15.050 đ/kg (Thương trường)")
add("thep","supply","TQ tuần 21–25/12: sản lượng thép cây 1,7026 triệu tấn (−1,69%); tổng tồn kho 4,4802 triệu tấn (+15.400 tấn), chấm dứt 10 tuần giảm (Mysteel)")
add("thep","demand","TQ tuần 21–25/12: tiêu thụ biểu kiến thép cây 1,6872 triệu tấn (−3,65%); thương nhân ít muốn tích trữ mùa đông (Mysteel)")
add("thep","risks","Hàm Đan (Hà Bắc) kích hoạt ứng phó ô nhiễm cấp II từ 27/12/2026, yêu cầu doanh nghiệp công nghiệp thực hiện biện pháp giảm phát thải khẩn cấp (Mysteel)")
src("thep","vnsteel","cnsteel","handan")

put("xi-mang", signal="du-cung", trend="up",
 headline="Nhiều hãng xi măng thông báo tăng 30.000–100.000 đ/tấn từ đầu năm 2027, dù tiêu thụ nội địa tháng 11/2026 giảm 9% và xuất khẩu giảm 17% so với tháng trước.",
 timing="28/12: lấy báo giá xi măng và bê tông trước 3/1/2027; tận dụng nhu cầu yếu để đàm phán, yêu cầu chứng minh mức tăng thực tế.")
add("xi-mang","supply","Từ đầu năm 2027: Thành Thắng tăng 63.600 đ/tấn (bao), 90.900 đ/tấn (rời), chưa VAT, từ 3/1/2027; Vicem Bỉm Sơn tăng 70.000 (bao), 100.000 (rời), đã gồm VAT (Thương hiệu & Công luận 27/12)")
add("xi-mang","demand","Tháng 11/2026: tiêu thụ nội địa ~7,33 triệu tấn (−9% so với tháng trước, +2% so với cùng kỳ); xuất khẩu xi măng và clinker ~2,84 triệu tấn (−17% so với tháng trước) (CIDC qua DNTT 27/12)")
src("xi-mang","cement","cemexp")

put("cat-da", headline="Cát, đá vẫn khan và ở mức cao: TP.HCM tháng 11/2026, cát bê tông bình quân 549.615 đ/m³ (+11,15% so với tháng 10), đá 1×2 805.250 đ/m³ (+10,93%).")
add("cat-da","supply","TP.HCM tháng 11/2026 (Sở XD, qua Thương trường 24/12): cát bê tông 549.615 đ/m³ (+11,15%), cát xây tô 493.647 (+6,59%), cát san lấp 406.767 (+8,39%), đá 1×2 805.250 đ/m³ (+10,93%)")
src("cat-da","sand")

put("be-tong", headline="Áp lực tăng giá bê tông từ đầu năm 2027: xi măng dự kiến tăng 30.000–100.000 đ/tấn, trong khi cát và đá tại TP.HCM tháng 11/2026 tăng trên 10% so với tháng trước.",
 timing="28/12: yêu cầu trạm trộn báo giá riêng cho phần giao trước và sau 3/1/2027; chỉ chấp nhận điều chỉnh theo tỷ trọng xi măng thực tế và đối chiếu ngưỡng điều chỉnh giá của hợp đồng tổng thầu.")
add("be-tong","supply","Xi măng dự kiến tăng 30.000–100.000 đ/tấn từ đầu năm 2027 do chi phí năng lượng, nguyên liệu và vận chuyển cao (Thương hiệu & Công luận 27/12)")
add("be-tong","levers","Yêu cầu trạm trộn đề xuất cấp phối dùng tro bay và thử nghiệm trước khi áp dụng; Sông Đà Cao Cường (Hải Phòng) sản xuất tro bay từ tro xỉ nhiệt điện (Nhân Dân 26/12)")
src("be-tong","cement","sand","fly")

put("nhom-kinh", headline="Nhôm LME giao ngay 23/12: 2.770 USD/tấn, kỳ hạn 3 tháng 2.669 USD/tấn. Ngày 27/12, một nhà máy nhôm 350.000 tấn/năm tại Vân Nam dừng sản xuất do sự cố; có thể gây tăng giá ngắn hạn nhưng chưa đổi kỳ vọng dư cung năm 2027.")
add("nhom-kinh","supply","Nhôm LME 23/12: giao ngay 2.770 USD/tấn (18/12: 2.925), kỳ hạn 3 tháng 2.669 USD/tấn; tồn kho 223.925 tấn (Westmetall)")
add("nhom-kinh","risks","27/12: nhà máy nhôm điện phân tại Vân Nam dừng toàn bộ bể điện phân; nếu dừng 2–3 tháng, ảnh hưởng sản lượng dự kiến không quá 100.000 tấn (新湖期货 qua 觀點網)")
put("nhom-kinh", timing="28/12: tiếp tục lấy báo giá gói mặt dựng 2027, tách giá nhôm cơ sở và phí gia công; tránh chốt vội nếu giá nhôm tăng ngắn hạn do sự cố Vân Nam.")
src("nhom-kinh","al","yunnan")

put("cap-dien", headline="Đồng LME giao ngay 23/12: 11.843 USD/tấn, gần như không đổi so với 18/12 (11.866). Dự báo đồng 2027 phân hóa: J.P. Morgan dự báo 11.000 USD/tấn nửa đầu năm, UBS dự báo 15.500 USD/tấn cuối năm.")
add("cap-dien","supply","Đồng LME 23/12: giao ngay 11.843 USD/tấn, kỳ hạn 3 tháng 11.911 USD/tấn; tồn kho 349.800 tấn (Westmetall)")
add("cap-dien","risks","Dự báo 2027 phân hóa: J.P. Morgan 11.000 USD/tấn (nửa đầu năm), UBS 15.500 USD/tấn (cuối năm), CICC 13.500–15.000 USD/tấn theo quý (东方财富网 28/12)")
src("cap-dien","cu","cu2027")

put("ong-nhua", trend="flat",
 headline="Nhựa Trung Quốc ngày 25/12 diễn biến trái chiều: PVC giao ngay Hoa Đông giảm 40 NDT/tấn còn 5.040–5.120 NDT/tấn; giá tham chiếu Trading Economics: PE 8.228, PP 8.620, PVC 5.156 NDT/tấn.")
add("ong-nhua","supply","PVC Trung Quốc 25/12: PVC đất đèn loại 5 tại Hoa Đông 5.040–5.120 NDT/tấn (−40), PVC ethylene 5.500–5.600 NDT/tấn (隆众资讯)")
add("ong-nhua","supply","Trading Economics 25/12: PE 8.228 NDT/tấn (+0,72% trong một tháng), PP 8.620 (−1,62%), PVC 5.156 (+2,14%)")
add("ong-nhua","levers","Dùng mức giảm của PVC giao ngay Trung Quốc để yêu cầu nhà cung cấp ống PVC báo lại giá; tách riêng PP/PE vì diễn biến khác PVC")
src("ong-nhua","pvc","pe","pp","pucte")

add("thang-may","risks","Vụ thang máy rơi tại khách sạn ở Vũng Tàu ngày 26/12/2026: nguyên nhân sơ bộ là lỗi cảm biến bằng tầng, dù thang còn hạn kiểm định → bổ sung kiểm tra cảm biến vào nghiệm thu và bảo trì (CafeF 28/12)")
src("thang-may","lift")

for c in ["tbvs","gach-da"]:
 add(c,"trade","Trung Quốc tháng 12/2026: giá vật liệu xây dựng giảm 0,6% so với tháng trước, giá gạch và sứ vệ sinh giảm ở các mức khác nhau; cước container quốc tế vẫn cao (中国陶瓷网 25/12)")
 add(c,"risks","Cước container xuất khẩu Trung Quốc tăng: SCFI 25/12 đạt 3.881,20 điểm (+1,8% tuần) → tách cước khỏi giá FOB khi so sánh")
 src(c,"cer","scfi")

add("tu-bep","levers","Triển lãm nội thất đặt riêng Quảng Châu 2027: khu chuyên đề không gian sống lành mạnh mở 27–30/3/2027; có thể dùng để khảo sát nhà cung cấp nội thất cao cấp (网易家居 27/12)")
src("tu-bep","furn")

d["freight"]["text"] = (
 "Rà soát 28/12: SCFI ngày 25/12 đạt 3.881,20 điểm, +1,8% so với tuần trước, tăng tuần thứ 5 liên tiếp; nhiều hãng tàu dự kiến tăng cước từ 1/1/2027. "
 "Rateseek cập nhật 15/12 (hiệu lực đến 12/1/2027), cước khởi điểm cảng–cảng: Shanghai → Hải Phòng 20GP 829 USD, 40HQ 1.230 USD; Shanghai → TP.HCM 20GP 899 USD, 40HQ 1.682 USD. "
 "Đây là giá thấp nhất được công bố, chưa gồm phụ phí có thể phát sinh; một số hãng báo cao hơn, ví dụ Shanghai → Hải Phòng 40GP của ASL 1.520 USD, Maersk 1.647 USD. "
 "Máy tính bên dưới dùng giá khởi điểm Shanghai → Hải Phòng (GIẢ ĐỊNH); cần thay bằng báo giá thực tế của forwarder. "
 "Theo bảng Rateseek 21/12, Nansha (Quảng Châu) → Hải Phòng từ 313 USD và Shenzhen → Hải Phòng từ 412 USD, nên hàng Phật Sơn/Quảng Đông cần so sánh thêm các cảng Nam Trung Quốc. "
 "Mức tham chiếu trước đó (27/11, trung bình 3 hãng): Shanghai → Hải Phòng 20GP 1.267 USD, 40HQ 1.689 USD; → TP.HCM 20GP 1.432 USD, 40HQ 1.909 USD. "
 "Khuyến nghị: đặt chỗ sớm cho hàng cần về trước Tết và yêu cầu forwarder báo giá trọn gói.")
d["freight"]["d20"] = 829
d["freight"]["d40"] = 1230
d["freight"]["source"] = dict(name="Rateseek – Shanghai → Hải Phòng/TP.HCM (15/12/2026); SCFI 25/12 qua 东方财富网 và FTNN (26/12)", url=U["hp"][1], date="2026-12-15")
save(p,d)

# ---------- Landed cost ----------
p="trends/data/landed-cost.json"; l=load(p)
l["updated"]="2026-12-28"
l["freight"]["hn"].update(d20=829,d40=1230)
l["freight"]["hcm"].update(d20=899,d40=1682)
l["freight"]["src"]=dict(name="Rateseek – cước khởi điểm cảng–cảng Shanghai → Hải Phòng / TP.HCM (cập nhật 15/12/2026, hiệu lực đến 12/1/2027)",url=U["hp"][1],date="2026-12-15")
l["freight"]["note"]=(
 "Rà soát 28/12/2026: dùng cước khởi điểm cảng–cảng trên Rateseek ngày 15/12 – Shanghai → Hải Phòng 20GP 829 / 40HQ 1.230 USD; → TP.HCM 20GP 899 / 40HQ 1.682 USD (https://www.rateseek.cn/en/fcl/cnsha-vnsgn). "
 "Đây là GIẢ ĐỊNH mức thấp, có thể chưa gồm phụ phí; các hãng khác báo cao hơn (Shanghai → Hải Phòng 40GP: ASL 1.520, Maersk 1.647 USD). "
 "Mức trước (27/11, trung bình 3 hãng): Hải Phòng 1.267 / 1.689 USD; TP.HCM 1.432 / 1.909 USD. "
 "SCFI 25/12 = 3.881,20 điểm (+1,8% tuần). Tuyến từ Nam Trung Quốc (Rateseek 21/12): Nansha → Hải Phòng từ 313 USD, Shenzhen → Hải Phòng từ 412 USD. "
 "Kiểm tra thêm kịch bản 'cước ×2' và thay bằng cước thực tế trong máy tính.")
l["freight"]["stale"]=False
save(p,l)

# ---------- Forecast drivers ----------
p="forecast/drivers.json"; f=load(p)
F={x["id"]:x for x in f["drivers"]}
def drv(i,summary,*keys,**kw):
 x=F[i]; x["summary"]=summary; x.update(kw)
 for k in reversed(keys):
  n,u,_=U[k]
  x["links"]=[y for y in x["links"] if y[1]!=u]
  x["links"].insert(0,[n,u])

drv("mideast",
 "Rủi ro vẫn còn (rà soát 28/12): Brent chốt 90,80 USD/thùng và WTI 80,93 USD/thùng phiên 24/12; cả hai giảm hơn 3% trong phiên 23/12. Tổng thống Trump loại trừ hành động quân sự ngay lập tức với Iran, nhưng hai tàu chở dầu bị tấn công ngoài khơi Oman và Houthi tuyên bố tấn công một số cơ sở tại Ả Rập Xê Út. SCFI 25/12 tăng 1,8% lên 3.881,20 điểm. Nếu leo thang trở lại, dầu, nhựa và phụ phí vận tải có thể tăng.",
 "oil","scfi")
drv("deesc",
 "Hạ nhiệt một phần (rà soát 28/12): Brent phiên 24/12 ở mức 90,80 USD/thùng, thấp hơn 95,44 USD/thùng ngày 27/11. Tuyên bố của Tổng thống Trump loại trừ hành động quân sự ngay lập tức với Iran giúp giảm lo ngại, nhưng rủi ro vận tải qua Hormuz chưa hết. Nếu căng thẳng tiếp tục giảm, giá năng lượng và nhựa có thể giảm thêm.",
 "oil")
drv("chinaprop",
 "Rà soát 28/12: Mysteel ghi nhận giá thép cây bình quân Trung Quốc tuần 21–25/12 là 3.204 NDT/tấn (−0,50% tuần); tiêu thụ biểu kiến giảm 3,65%, tổng tồn kho tăng 15.400 tấn lên 4,4802 triệu tấn, chấm dứt 10 tuần giảm. Thương nhân ít muốn tích trữ mùa đông; Mysteel dự báo giá tuần tới dao động ở vùng thấp. Giá vật liệu xây dựng Trung Quốc tháng 12 giảm 0,6% so với tháng trước.",
 "cnsteel","cer")
drv("chinastim",
 "Rà soát 28/12: sản lượng thép cây Trung Quốc tuần 21–25/12 giảm 1,69% còn 1,7026 triệu tấn, tuần giảm thứ tư liên tiếp; sản lượng thấp và chi phí than cốc hỗ trợ giá. Hàm Đan kích hoạt ứng phó ô nhiễm cấp II từ 27/12, yêu cầu doanh nghiệp công nghiệp giảm phát thải khẩn cấp. Nếu cắt giảm sản lượng mở rộng, giá thép có thể phục hồi, nhưng nhu cầu yếu vẫn hạn chế đà tăng.",
 "cnsteel","handan")
drv("hpg",
 "Rà soát 28/12: ngày 23/12, Hòa Phát miền Bắc tăng D10 CB300 từ 14.210 lên 15.120 đ/kg (+6,4%) và thép cuộn CB240 từ 14.920 lên 15.220 đ/kg (+2,0%). Đến 27/12, giá nội địa ổn định: Hòa Phát CB240 15.220 đ/kg, D10 CB300 15.120 đ/kg. Diễn biến này trái với giá thép Trung Quốc đang giảm nhẹ.",
 "vnsteel",title="Hòa Phát tăng giá thép xây dựng từ 23/12/2026; giá nội địa giữ ổn định đến 27/12")
F["hpg"]["links"]=[y for y in F["hpg"]["links"] if y[1]!="https://steelonline.vn/price-list"]
F["hpg"]["links"].insert(1,["SteelOnline 23/12/2026 – bảng giá thép","https://steelonline.vn/price-list"])
drv("copper",
 "Rà soát 28/12: đồng LME giao ngay 23/12 là 11.843 USD/tấn, kỳ hạn 3 tháng 11.911 USD/tấn (18/12: giao ngay 11.866). Dự báo 2027 phân hóa: J.P. Morgan dự báo 11.000 USD/tấn trong nửa đầu năm, UBS 15.500 USD/tấn cuối năm; CICC dự báo 13.500–15.000 USD/tấn theo quý. Nguồn cung mỏ Chile vẫn chịu áp lực do mỏ già hóa và hàm lượng quặng giảm. Hàm ý: chốt cáp theo công thức LME, chia nhiều đợt.",
 "cu","cu2027")
drv("alu",
 "Rà soát 28/12: nhôm LME giao ngay 23/12 là 2.770 USD/tấn, kỳ hạn 3 tháng 2.669 USD/tấn (18/12: giao ngay 2.925). Ngày 27/12, một nhà máy nhôm điện phân công suất 350.000 tấn/năm tại Vân Nam dừng sản xuất do sự cố; giá có thể tăng ngắn hạn. 新湖期货 cho rằng sự cố không làm thay đổi kỳ vọng dư cung toàn cầu năm 2027 (trước sự cố dự báo gần 1,4 triệu tấn).",
 "al","yunnan")
drv("coal",
 "Rà soát 28/12: than cám Q5000 tại cảng Tần Hoàng Đảo ngày 23/12 đạt 980 NDT/tấn (+64,7% so với đầu năm), làm tăng chi phí nhiên liệu sản xuất xi măng khoảng 35–50 NDT/tấn. Tại Trung Quốc, nhu cầu xi măng yếu khiến doanh nghiệp khó chuyển phần chi phí này sang giá bán; tại Việt Nam, nhiều hãng xi măng thông báo tăng giá từ đầu năm 2027.",
 "coal","cement")
drv("cementvn",
 "Rà soát 28/12: nhiều doanh nghiệp thông báo tăng giá 30.000–100.000 đ/tấn từ đầu năm 2027. Thành Thắng từ 3/1/2027 tăng 63.600 đ/tấn (bao) và 90.900 đ/tấn (rời), chưa VAT; Vicem Bỉm Sơn tăng 70.000 (bao) và 100.000 (rời), đã gồm VAT. Kìm hãm: tháng 11/2026 tiêu thụ nội địa giảm 9% và xuất khẩu giảm 17% so với tháng trước. Hàm ý: yêu cầu báo giá bê tông, vữa trước 3/1/2027 và đối chiếu ngưỡng ±3%/±5% trong hợp đồng tổng thầu.",
 "cement","cemexp",title="Xi măng VN tăng giá đợt mới từ đầu năm 2027 (30.000–100.000 đ/tấn)")
drv("sand",
 "Rà soát 28/12: theo giá công bố TP.HCM tháng 11/2026, cát bê tông bình quân 549.615 đ/m³ (+11,15% so với tháng 10), cát xây tô 493.647 (+6,59%), cát san lấp 406.767 (+8,39%), đá 1×2 805.250 đ/m³ (+10,93%). Nhu cầu từ hạ tầng, giải ngân đầu tư công và sửa chữa trước Tết tiếp tục hỗ trợ giá; nguồn cát tự nhiên phụ thuộc trữ lượng, giấy phép khai thác và vận chuyển.",
 "sand",title="Khan hiếm cát, đá (TP.HCM tháng 11/2026: cát bê tông +11,15%, đá 1×2 +10,93%)")
drv("vnrate",
 "Rà soát 28/12: tác động hỗ trợ từ việc giảm lãi suất tháng 10 chưa thể hiện rõ trên thị trường nhà ở. VnExpress 28/12 dẫn CBRE: giá chào bán căn hộ thứ cấp bình quân tại Hà Nội quý III khoảng 60 triệu đồng/m² (−5% so với quý trước); tại TP.HCM giảm khoảng 4%. Người mua vẫn thận trọng vì giá cao và chi phí vay đắt đỏ. Nhu cầu từ các dự án hạ tầng vẫn hỗ trợ tiêu thụ vật liệu. Mức tác động là GIẢ ĐỊNH của người phân tích.",
 "re")
f["reviewed"]="2026-12-28"
save(p,f)
print("updated scm, landed-cost, drivers")
