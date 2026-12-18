# Thiết kế Cây chỉ số KPI và Dashboard quản trị điều hành doanh nghiệp (BI)

> **Nhóm chuyên môn:** AI Agent, Tự động hóa & BI Dữ liệu | **Kho độc lập:** `vbc-official/aia-executive-bi-kpi-tree` | **Giấy phép:** MIT

Xây dựng cây chỉ số KPI (KPI Driver Tree) liên kết từ mục tiêu tài chính cấp công ty đến từng chỉ số vận hành của bộ phận, chuẩn hóa định nghĩa Metric Layer và thiết kế bố cục Dashboard BI (Power BI/Looker/Metabase) trực quan, hành động được.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thiết kế Cây chỉ số KPI và Dashboard quản trị điều hành doanh nghiệp (BI)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Ban giám đốc có nhiều biểu đồ đẹp trên Power BI/Looker nhưng mỗi phòng ban báo cáo một kiểu số liệu khác nhau và không biết chỉ số nào kéo lợi nhuận đi xuống.
- Doanh nghiệp chuẩn bị xây dựng hệ thống BI mới và cần bản thiết kế kiến trúc chỉ số trước khi cắm vào database.
- Dashboard hiện tại nhồi nhét quá nhiều biểu đồ gây rối mắt, chậm tải và không trả lời được câu hỏi 'cần hành động gì tiếp theo'.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `aia-executive-bi-kpi-tree` để thực hiện: Thiết kế Cây chỉ số KPI và Dashboard quản trị điều hành doanh nghiệp (BI)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thiết kế Cây chỉ số KPI và Dashboard quản trị điều hành doanh nghiệp (BI)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thiết kế Cây chỉ số KPI và Dashboard quản trị điều hành doanh nghiệp (BI)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Phương pháp phân rã cây chỉ số tài chính - vận hành (DuPont / SaaS & Retail KPI Driver Tree).
- Nguyên tắc thiết kế trực quan hóa dữ liệu (Visual Hierarchy, Pre-attentive Attributes, tối đa 5-7 KPI chính trên một màn hình điều hành).
- Chuẩn Quản trị dữ liệu (Single Source of Truth): mỗi chỉ số chỉ có một công thức chuẩn duy nhất trong tầng ngữ nghĩa (Semantic/Metric Layer).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Mô hình kinh doanh & Mục tiêu chiến lược** | Ngành nghề (Bán lẻ, TMĐT, SaaS, Dịch vụ B2B) và 3 mục tiêu trọng tâm trong 6-12 tháng tới. |
| **Danh sách bảng dữ liệu hiện có** | Các nguồn dữ liệu đang có sẵn (Đơn hàng, Kho, CRM, Kế toán, Quảng cáo) và độ trễ cập nhật. |
| **Đối tượng sử dụng Dashboard** | Phân tách rõ cấp CEO (chiến lược), Trưởng bộ phận (chẩn đoán) và Nhân viên (tác nghiệp). |
| **Công cụ BI mục tiêu** | Power BI, Looker Studio, Metabase, Apache Superset hoặc Tableau. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Mô hình kinh doanh & Mục tiêu chiến lược": "<Ngành nghề (Bán lẻ, TMĐT, SaaS, Dịch vụ B2B) và >",
  "Danh sách bảng dữ liệu hiện có": "<Các nguồn dữ liệu đang có sẵn (Đơn hàng, Kho, CR>",
  "Đối tượng sử dụng Dashboard": "<Phân tách rõ cấp CEO (chiến lược), Trưởng bộ phậ>",
  "Công cụ BI mục tiêu": "<Power BI, Looker Studio, Metabase, Apache Supers>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xây dựng Cây chỉ số KPI (Driver Tree) từ trên xuống
  - Xác định 1-2 chỉ số North Star cấp công ty (ví dụ: Lợi nhuận gộp, Doanh thu thuần định kỳ) ở gốc cây.
  - Phân rã toán học thành các nhánh chỉ số dẫn dắt (Ví dụ: Doanh thu = Khách mới * Tỷ lệ chuyển đổi * AOV + Khách cũ * Tần suất mua lại * AOV) để xác định đòn bẩy tăng trưởng.

### Bước 2: Chuẩn hóa Từ điển chỉ số (Metric Dictionary)
  - Định nghĩa rõ cho từng KPI: Công thức tính chính xác, Nguồn bảng/cột gốc, Điều kiện lọc (loại trừ đơn hủy/nhân viên test), Đơn vị và Tần suất cập nhật.
  - Chốt sự đồng thuận định nghĩa giữa các trưởng phòng ban (Kế toán - Kinh doanh - Marketing) để chấm dứt tình trạng 'mỗi phòng một số'.

### Bước 3: Thiết kế phân tầng Dashboard theo 3 cấp độ (Overview - Diagnostic - Detail)
  - Tầng 1 (Executive Overview): hiển thị KPI Cards kèm so sánh Target/Kỳ trước và biểu đồ xu hướng chính.
  - Tầng 2 & 3 (Diagnostic & Detail): cho phép drill-down theo kênh, chi nhánh, nhóm sản phẩm và bảng chi tiết chỉ khi cần điều tra nguyên nhân.

### Bước 4: Lựa chọn loại biểu đồ chuẩn và tối ưu hiệu năng truy vấn
  - Áp dụng đúng biểu đồ cho từng mục đích (Line cho xu hướng thời gian, Bar ngang cho xếp hạng, Waterfall cho phân rã lợi nhuận; hạn chế Pie chart quá 4 phần).
  - Tạo bảng tổng hợp trước (Pre-aggregated tables / Materialized Views) ở tầng database để Dashboard tải dưới 3 giây.

### Bước 5: Kiểm thử số liệu chéo và đào tạo sử dụng
  - Đối chiếu ngẫu nhiên 5-10 số liệu trên Dashboard với báo cáo kế toán/ERP gốc trong cùng kỳ thời gian.
  - Gắn chú thích giải thích công thức (tooltip) ngay trên tiêu đề KPI để người xem mới không hiểu nhầm.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc thiết kế 5 giây: Người điều hành nhìn vào màn hình đầu tiên trong 5 giây phải biết ngay tình hình đang Tốt hay Xấu so với mục tiêu.
- Quy tắc phân biệt Lagging vs Leading Indicator: Mỗi chỉ số kết quả (Doanh thu chốt) phải đi kèm ít nhất 1 chỉ số dẫn dắt sớm (Số Lead đạt chuẩn, Tỷ lệ chuyển đổi).
- Giới hạn mật độ hiển thị: Tối đa 6-8 thẻ/biểu đồ trên một trang Dashboard điều hành để giữ độ tập trung.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Đưa quá nhiều chỉ số phù phiếm (Vanity Metrics như tổng lượt xem, tổng tài khoản đăng ký tích lũy) làm lu mờ chỉ số hiệu quả thực chất.
- [!] Thiết kế một Dashboard khổng lồ dùng chung cho cả CEO lẫn nhân viên nhập liệu dẫn đến vừa thừa vừa thiếu thông tin.
- [!] Viết các phép tính phức tạp trực tiếp trên file BI thay vì đẩy xuống tầng SQL/Warehouse, gây sai lệch giữa các báo cáo khác nhau.

### Checklist đầu ra bắt buộc
- [ ] Sơ đồ Cây chỉ số KPI (KPI Driver Tree) phân rã toán học đầy đủ từ gốc đến ngọn.
- [ ] Tài liệu Từ điển chỉ số (Metric Dictionary) có công thức SQL/DAX chuẩn và điều kiện lọc.
- [ ] Bản thiết kế Wireframe Dashboard 3 tầng (Overview - Diagnostic - Detail).
- [ ] Biên bản đối soát số liệu khớp 100% với hệ thống nguồn gốc.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/aia-executive-bi-kpi-tree.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\aia-executive-bi-kpi-tree` (Windows) hoặc `~/.gemini/config/plugins/aia-executive-bi-kpi-tree` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/aia-executive-bi-kpi-tree/` vào `.agents/skills/aia-executive-bi-kpi-tree` hoặc `.claude/skills/aia-executive-bi-kpi-tree`.

### Cấu trúc tệp trong Repository
```text
aia-executive-bi-kpi-tree/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/aia-executive-bi-kpi-tree/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
