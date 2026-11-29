# Rà soát thứ Hai 30/11/2026: vá trends/data/scm.json (cước), trends/data/landed-cost.json (cước – TSL 15/10 sắp quá hạn 45 ngày), forecast/drivers.json.
# Không đổi signal/trend nhóm hàng. Nguồn: SCFI 27/11 (Liberty Times/UDN), Rateseek 27–28/11, CNBC/Reuters 27/11 (Brent), Westmetall (LME 27/11), Sina/长江有色 27/11, BIDC (xi măng).
import json, unicodedata
N = lambda s: unicodedata.normalize("NFC", s)
def nf(o):
    if isinstance(o, str): return N(o)
    if isinstance(o, list): return [nf(x) for x in o]
    if isinstance(o, dict): return {k: nf(v) for k, v in o.items()}
    return o
LTN = "https://stock.ltn.com.tw/article/q2znfhn4hm3v"
RS_HP = "https://www.rateseek.cn/en/fcl/cnsha-vnhph"; RS_SG = "https://www.rateseek.cn/en/fcl/cnsha-vnsgn"; RS_SZ = "https://www.rateseek.cn/en/fcl/cnszx-vnhph"
CNBC = "https://www.cnbc.com/2026/11/27/brent-oil-wti-hormuz-middle-east.html"
FTXT = ("Cước biển (rà soát 30/11): SCFI 27/11 = 3.569,54 điểm (+65,76; +1,88% tuần), chấm dứt 3 tuần giảm; tuyến Viễn Đông → Đông Nam Á +56 USD lên 1.208 USD/TEU (+4,86%) (20/11: 1.152). "
        "Chào giá trực tuyến Rateseek cập nhật 27/11 (hiệu lực 26/11–10/12, 8 ngày): Shanghai → Hải Phòng 20GP 1.245–1.284 USD, 40HQ 1.660–1.712 USD; Shanghai → TP.HCM 20GP 1.408–1.452 USD, 40HQ 1.877–1.935 USD. "
        "Cảng Nam Trung Quốc rẻ hơn nhiều: Shenzhen → Hải Phòng (28/11, hiệu lực 3–7 ngày) 20GP 324–475 USD, 40HQ 545–680 USD → hàng Phật Sơn nên xuất qua Shekou/Nansha. "
        "Bảng TSL 10/2026 (Shanghai → HP 20GP 650–830, 40HQ 1.060–1.560; → HCM 20GP 645–900, 40HQ 1.190–1.600) chưa có bản mới. Brent 95,44 USD/thùng (27/11), tăng ~3% tuần do tàu ở Hormuz và lọc dầu Ả Rập Xê Út bị tấn công → phụ phí nhiên liệu khó giảm tiếp. "
        "Khuyến nghị: book hàng TQ cần về trước Tết ngay đầu tháng 12, yêu cầu forwarder báo giá theo cảng xếp thực tế.")

# 1) scm.json – cước
p = "trends/data/scm.json"; d = json.load(open(p, encoding="utf-8"))
d["updated"] = "2026-11-30"
d["freight"]["text"] = N(FTXT)
d["freight"]["source"] = nf({"name": "Rateseek – Shanghai → Hải Phòng/TP.HCM FCL (cập nhật 27/11/2026); SCFI 27/11 qua Liberty Times; Brent qua CNBC 27/11", "url": RS_HP, "date": "2026-11-27"})
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# 2) landed-cost.json – cước dùng trong bảng so sánh (Shanghai, bảo thủ)
p = "trends/data/landed-cost.json"; L = json.load(open(p, encoding="utf-8"))
L["freight"]["hn"].update(d20=1267, d40=1689)   # TB 3 hãng (COSCO/Wan Hai/RCL): 20GP 1.245/1.271/1.284; 40HQ 1.660/1.695/1.712
L["freight"]["hcm"].update(d20=1432, d40=1909)  # TB 3 hãng (PIL/Wan Hai/T.S. Lines): 20GP 1.436/1.452/1.408; 40HQ 1.916/1.935/1.877
L["freight"]["src"] = nf({"name": "Rateseek – chào giá FCL Shanghai → Hải Phòng / TP.HCM (cập nhật 27/11/2026, hiệu lực 26/11–10/12)", "url": RS_HP, "date": "2026-11-27"})
L["freight"]["note"] = N("Rà soát 30/11/2026: trung bình chào giá 3 hãng trên Rateseek 27/11 – Shanghai → HP (COSCO, Wan Hai, RCL) 20GP 1.245–1.284 / 40HQ 1.660–1.712 USD; → TP.HCM (PIL, Wan Hai, T.S. Lines) 20GP 1.408–1.452 / 40HQ 1.877–1.935 USD. "
    "Đây là mức BẢO THỦ: Rateseek ghi giá có thể gồm phí đầu Trung Quốc (THC, chứng từ, seal) – với đơn FOB phần này do người bán chịu. Đối chiếu: SCFI 27/11 tuyến Viễn Đông → Đông Nam Á 1.208 USD/TEU (+4,86% tuần); bảng TSL 10/2026 thấp hơn (HP 20GP 650–830, 40HQ 1.060–1.560 USD). "
    "Hàng Phật Sơn/Quảng Đông xuất qua Thâm Quyến rẻ hơn nhiều: Shenzhen → HP 20GP 324–475, 40HQ 545–680 USD (Rateseek 28/11) – GIẢ ĐỊNH chung dùng mức Shanghai; xem độ nhạy 'cước ×2' và tự thay mức cước thực tế trong máy tính.")
L["freight"]["stale"] = False
srcs = L.setdefault("freight", {}).get("links")
json.dump(L, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# 3) drivers.json
p = "forecast/drivers.json"; D = json.load(open(p, encoding="utf-8"))
D["reviewed"] = "2026-11-30"
X = {x["id"]: x for x in D["drivers"]}
x = X["mideast"]
x["summary"] = N("Rủi ro tăng trở lại (rà soát 30/11): Brent T1/2027 chốt 95,44 USD/thùng ngày 27/11 (−1,2% phiên) nhưng +~3% cả tuần – tuần tăng đầu tiên trong tháng 11, trong phiên có lúc cao nhất từ 9/11; WTI 83,08 USD. Nguyên nhân: Iran tiếp tục tấn công tàu qua Hormuz và tuyên bố giữ eo biển đóng, Mỹ phong tỏa Iran; lọc dầu Jazan (Aramco) dừng một phần sau khi trúng đạn, Houthi nhận tấn công Ras Tanura. OPEC+ được dự kiến giữ nguyên sản lượng Q1/2027; ANZ cho rằng Brent vẫn có thể vượt 100 USD. Mốc trước: 92,57 USD (9/11), 117,64 USD (30/10). Leo thang sẽ đẩy dầu, than, nhựa (PP/PE/PVC), nhựa đường và phụ phí nhiên liệu vận tải; SCFI tuyến Đông Nam Á đã +4,86% tuần (27/11).")
x["links"] = [[N("CNBC/Reuters 27/11/2026 – Brent 95,44 USD, tuần tăng đầu tiên tháng 11"), CNBC], [N("Liberty Times 27/11/2026 – SCFI 3.569,54; Đông Nam Á 1.208 USD/TEU"), LTN]] + [l for l in x["links"] if "drewry" in l[1] or "tradingeconomics" in l[1] or "euronext" in l[1]]
x = X["copper"]
x["summary"] = N("Bật mạnh cuối tuần (rà soát 30/11): LME đồng giá chính thức 12.311,5 USD/t ngày 27/11 (+2,9% phiên) – sau khi chạm vùng thấp nhất từ 3/2026 tuần trước (kỳ hạn 3 tháng 12.202 USD ngày 20/11); vẫn thấp hơn đỉnh 08/09 (~14.533) khoảng 15%. Đồng 1# Trường Giang 97.000 NDT/tấn (27/11, +1.910), bù giá 2.520. Hỗ trợ: tồn kho sẵn giao TQ khan, Chile giảm sản lượng, cầu lưới điện/data center. Rủi ro giảm: nghi ngại định giá cổ phiếu AI, USD mạnh, thuế đồng tinh luyện Mỹ có thể bị hủy. Hàm ý: biến động ngày ±3% → chốt cáp theo công thức LME trung bình tháng, không giá cố định dài.")
x["links"] = [[N("Westmetall – LME Cu official 2026 (27/11: 12.311,5)"), "https://www.westmetall.com/en/markdaten.php?action=table&field=LME_Cu_cash&year=2026"], [N("Sina/长江有色 27/11/2026 – đồng 97.000 NDT (+1.910), nhôm A00 22.960 NDT"), "https://finance.sina.com.cn/money/future/indu/2026-11-27/doc-inkacvhk7914834.shtml"], [N("Trading Economics – Copper"), "https://tradingeconomics.com/commodity/copper"]]
x = X["alu"]
x["summary"] = N("Đi ngang (rà soát 30/11): LME nhôm giá chính thức 2.983 USD/t ngày 27/11 (+0,1%) – thấp hơn 3.117 (6/11); kỳ hạn 3 tháng thấp hơn giao ngay nhiều (backwardation, 20/11: 3 tháng 2.831,5 so với giao ngay 3.184,5). Nhôm A00 Trường Giang 22.960 NDT/tấn (27/11, +260), thấp hơn 23.540 (9/11). Áp lực giảm: EGA khôi phục dần Al Taweelah, xuất khẩu nhôm TQ tăng, Indonesia mở rộng. Hỗ trợ: Brent hồi lên 95 USD, rủi ro vùng Vịnh. Dài hạn: Chalieco ký EPC alumin Bình Phước 2,4 triệu tấn/năm (27 tháng) – nguồn alumin nội địa VN sau 2029.")
x["links"] = [[N("Westmetall – LME Al official 2026 (27/11: 2.983)"), "https://www.westmetall.com/en/markdaten.php?action=table&field=LME_Al_cash&year=2026"], [N("Sina/长江有色 27/11/2026 – nhôm A00 22.960 NDT (+260)"), "https://finance.sina.com.cn/money/future/indu/2026-11-27/doc-inkacvhk7914834.shtml"], [N("Chinalco 25/11/2026 – EPC alumin Bình Phước"), "https://zlwebsite.chinalco.com.cn/pub/zljt/xwzx/xwzx_qydt/202611/t20261125_182125.html"], [N("Trading Economics – Aluminum"), "https://tradingeconomics.com/commodity/aluminum"]]
x = X["cementvn"]
x["title"] = N("Xi măng VN tăng giá đợt mới (Hà Tiên +50k đ/t từ 01/12, FICO-YTL +50k đ/t từ 15/12/2026)")
x["summary"] = N("Rà soát 30/11: sau INSEE (+50–100k đ/t từ 10–15/10), ngày 26/11 Xi măng Hà Tiên báo tăng 50.000 đ/tấn (gồm VAT) toàn quốc từ 01/12/2026 (bao 50 kg, xá, Jumbo); FICO-YTL tăng 50.000 đ/tấn từ 15/12 cho xi măng xá công nghiệp và PCB40 xá. Hội VLXD (BIDC): bê tông dùng 250–400 kg xi măng/m³ → +12.500–20.000 đ/m³; phía Bắc có thể chịu áp lực tương tự nếu nhiên liệu, điện, vận tải tăng. Kìm hãm: công suất toàn ngành dư, clinker TQ xuất khẩu mạnh → khó tăng đột biến. Hàm ý: đối chiếu ngưỡng ±3%/±5% trong HĐ tổng thầu – cần tính % tăng của +50k đ/t trên đơn giá xi măng gốc trong HĐ để xem có chạm ngưỡng điều chỉnh với dự án phía Nam.")
x["links"] = [[N("Hội VLXD (vatlieuxaydung.org.vn) – xi măng tăng giá từ tháng 12"), "https://vatlieuxaydung.org.vn/xi-mang-tang-gia-tu-thang-12-se-tac-dong-the-nao-den-cac-loai-vat-lieu-xay-dung-khac"]] + x["links"]
json.dump(D, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
