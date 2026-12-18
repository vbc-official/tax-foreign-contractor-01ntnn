# Tính và kê khai Thuế Nhà thầu nước ngoài 01/NTNN (Ads, Cloud, SaaS)

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Kho độc lập:** `vbc-official/tax-foreign-contractor-01ntnn` | **Giấy phép:** MIT

Xác định nghĩa vụ, tính toán chính xác thuế GTGT và thuế TNDN (theo phương pháp trực tiếp/tỷ lệ) cho các hợp đồng với nhà thầu nước ngoài (Facebook/Meta, Google Ads, AWS, SaaS, bản quyền phần mềm, tư vấn) và lập tờ khai 01/NTNN.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Tính và kê khai Thuế Nhà thầu nước ngoài 01/NTNN (Ads, Cloud, SaaS)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp Việt Nam chi trả tiền cho tổ chức/cá nhân nước ngoài cung cấp dịch vụ xuyên biên giới: quảng cáo số (Meta, Google, TikTok), điện toán đám mây (AWS, Azure, GCP), phần mềm SaaS, hoa hồng môi giới, bản quyền.
- Cần xác định hợp đồng ký giá NET (bên Việt Nam chịu thuế thay) hay GROSS (nhà thầu chịu thuế) để quy đổi doanh thu tính thuế.
- Lập Tờ khai Thuế Nhà thầu nước ngoài Mẫu 01/NTNN theo từng lần phát sinh (hạn 10 ngày) hoặc theo tháng (hạn ngày 20 tháng sau).

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `tax-foreign-contractor-01ntnn` để thực hiện: Tính và kê khai Thuế Nhà thầu nước ngoài 01/NTNN (Ads, Cloud, SaaS)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Tính và kê khai Thuế Nhà thầu nước ngoài 01/NTNN (Ads, Cloud, SaaS)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Tính và kê khai Thuế Nhà thầu nước ngoài 01/NTNN (Ads, Cloud, SaaS)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Thông tư 103/2014/TT-BTC hướng dẫn thực hiện nghĩa vụ thuế áp dụng đối với tổ chức, cá nhân nước ngoài kinh doanh tại Việt Nam (Thuế Nhà thầu nước ngoài).
- Luật Thuế GTGT 48/2024/QH15 và Luật Thuế TNDN 67/2025/QH15 về đối tượng chịu thuế và tỷ lệ % tính thuế GTGT/TNDN đối với nhà cung cấp nước ngoài.
- Quy định về việc nhà cung cấp nước ngoài (như Google, Meta, Microsoft...) đã đăng ký nộp thuế trực tiếp tại Cổng thông tin điện tử Tổng cục Thuế VN (tổng hợp tại danh sách NCCNN).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Hợp đồng / Invoice nước ngoài** | Nội dung dịch vụ (quảng cáo, phần mềm, bản quyền, dịch vụ thông thường), điều khoản giá NET hay GROSS. |
| **Trạng thái đăng ký thuế của NCCNN** | Kiểm tra nhà cung cấp nước ngoài có nằm trong danh sách đã tự kê khai nộp thuế trực tiếp tại Cổng NCCNN (etaxvn.gdt.gov.vn) hay chưa. |
| **Chứng từ thanh toán quốc tế** | Lệnh chuyển tiền (T/T), sao kê thẻ tín dụng công ty và ngày thanh toán thực tế. |
| **Hồ sơ Hiệp định tránh đánh thuế 2 lần** | Giấy chứng nhận cư trú (COR) nếu xin miễn/giảm thuế TNDN theo Hiệp định DTA (nếu có). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Hợp đồng / Invoice nước ngoài": "<Nội dung dịch vụ (quảng cáo, phần mềm, bản quyền>",
  "Trạng thái đăng ký thuế của NCCNN": "<Kiểm tra nhà cung cấp nước ngoài có nằm trong da>",
  "Chứng từ thanh toán quốc tế": "<Lệnh chuyển tiền (T/T), sao kê thẻ tín dụng công>",
  "Hồ sơ Hiệp định tránh đánh thuế 2 lần": "<Giấy chứng nhận cư trú (COR) nếu xin miễn/giảm t>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra đối tượng và trường hợp NCCNN tự nộp thuế
  - Tra cứu trên Cổng thông tin điện tử Tổng cục Thuế xem NCCNN (Google, Meta, TikTok, Apple...) đã đăng ký nộp thuế trực tiếp với giao dịch B2B chưa.
  - Nếu NCCNN chưa tự nộp cho giao dịch B2B (hoặc yêu cầu bên VN khấu trừ nộp thay theo hợp đồng), doanh nghiệp Việt Nam bắt buộc phải khấu trừ, kê khai và nộp thay 01/NTNN.

### Bước 2: Phân loại tỷ lệ % thuế GTGT và thuế TNDN theo bản chất dịch vụ
  - Dịch vụ thông thường / Quảng cáo số / Cloud / SaaS (không phải bản quyền phần mềm): GTGT 5%, TNDN 5%.
  - Tiền bản quyền (Royalty): GTGT Không chịu thuế (phần mềm) hoặc 5% (bản quyền khác), TNDN 10%. Thương mại cung cấp hàng hóa kèm dịch vụ: áp dụng tỷ lệ tương ứng hoặc tách giá trị.

### Bước 3: Quy đổi doanh thu tính thuế (trường hợp giá NET vs GROSS)
  - Nếu hợp đồng giá GROSS (thuế nằm trong giá): Doanh thu tính thuế TNDN = Giá hợp đồng; Thuế TNDN = Giá HĐ x Tỷ lệ TNDN; Doanh thu tính thuế GTGT = Giá HĐ; Thuế GTGT = Giá HĐ x Tỷ lệ GTGT.
  - Nếu hợp đồng giá NET (DN Việt Nam gánh thuế): Quy đổi theo công thức nối tiếp: Doanh thu tính TNDN = Doanh thu NET / (1 - Tỷ lệ TNDN); Doanh thu tính GTGT = Doanh thu tính TNDN / (1 - Tỷ lệ GTGT).

### Bước 4: Lập Tờ khai 01/NTNN và nộp thuế đúng thời hạn
  - Kê khai theo từng lần phát sinh (nộp trong vòng 10 ngày kể từ ngày thanh toán) hoặc đăng ký kê khai theo tháng (nộp chậm nhất ngày 20 tháng sau).
  - Nộp tiền thuế GTGT nộp thay (tiểu mục 1701) và thuế TNDN nộp thay (tiểu mục 1052).

### Bước 5: Hạch toán khấu trừ GTGT đầu vào và chi phí được trừ TNDN
  - Chứng từ nộp thuế GTGT thay nhà thầu nước ngoài là căn cứ để kê khai khấu trừ thuế GTGT đầu vào trên tờ khai 01/GTGT kỳ tương ứng.
  - Nếu hợp đồng thỏa thuận giá NET (bên VN chịu thuế), phần thuế nhà thầu nộp thay được tính vào chi phí được trừ khi tính thuế TNDN.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Công thức quy đổi giá NET (GTGT 5%, TNDN 5%): Doanh thu tính TNDN = NET / (1 - 0,05); Doanh thu tính GTGT = Doanh thu tính TNDN / (1 - 0,05).
- Công thức tính thuế (Phương pháp trực tiếp): Thuế TNDN = Doanh thu tính TNDN x Tỷ lệ TNDN; Thuế GTGT = Doanh thu tính GTGT x Tỷ lệ GTGT.
- Thuế GTGT nộp thay nhà thầu nước ngoài được khấu trừ đầu vào trên 01/GTGT nếu phục vụ SXKD chịu thuế GTGT.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Thanh toán chi phí quảng cáo Facebook/Google bằng thẻ tín dụng cá nhân hoặc công ty nhưng không kê khai 01/NTNN và không kiểm tra hóa đơn có thuế hay chưa, dẫn đến bị loại toàn bộ chi phí quảng cáo và truy thu thuế nhà thầu.
- [!] Tính nhầm công thức giá NET bằng cách lấy trực tiếp Giá NET x 5% mà không thực hiện phép chia quy đổi (1 - tỷ lệ %).
- [!] Nhầm lẫn giữa phí dịch vụ phần mềm SaaS (TNDN 5%) và tiền bản quyền chuyển giao quyền sử dụng (TNDN 10%).

### Checklist đầu ra bắt buộc
- [ ] Bảng tính quy đổi doanh thu NET/GROSS và xác định tỷ lệ GTGT/TNDN từng hợp đồng.
- [ ] Tờ khai 01/NTNN (XML/PDF) nộp đúng hạn (10 ngày hoặc ngày 20 tháng sau).
- [ ] Giấy nộp tiền NSNN (đúng tiểu mục GTGT nộp thay và TNDN nộp thay) làm chứng từ khấu trừ trên 01/GTGT.
- [ ] Bộ hồ sơ chứng từ thanh toán quốc tế, Invoice và tra cứu trạng thái NCCNN.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/tax-foreign-contractor-01ntnn.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\tax-foreign-contractor-01ntnn` (Windows) hoặc `~/.gemini/config/plugins/tax-foreign-contractor-01ntnn` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/tax-foreign-contractor-01ntnn/` vào `.agents/skills/tax-foreign-contractor-01ntnn` hoặc `.claude/skills/tax-foreign-contractor-01ntnn`.

### Cấu trúc tệp trong Repository
```text
tax-foreign-contractor-01ntnn/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/tax-foreign-contractor-01ntnn/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
