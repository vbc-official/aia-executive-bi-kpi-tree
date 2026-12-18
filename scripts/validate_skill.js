#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "458",
  "slug": "aia-executive-bi-kpi-tree",
  "title": "Thiết kế Cây chỉ số KPI và Dashboard quản trị điều hành doanh nghiệp (BI)",
  "description": "Xây dựng cây chỉ số KPI (KPI Driver Tree) liên kết từ mục tiêu tài chính cấp công ty đến từng chỉ số vận hành của bộ phận, chuẩn hóa định nghĩa Metric Layer và thiết kế bố cục Dashboard BI (Power BI/Looker/Metabase) trực quan, hành động được.",
  "category": "AI Agent, Tự động hóa & BI Dữ liệu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Mô hình kinh doanh & Mục tiêu chiến lược",
      "detail": "Ngành nghề (Bán lẻ, TMĐT, SaaS, Dịch vụ B2B) và 3 mục tiêu trọng tâm trong 6-12 tháng tới."
    },
    {
      "field": "Danh sách bảng dữ liệu hiện có",
      "detail": "Các nguồn dữ liệu đang có sẵn (Đơn hàng, Kho, CRM, Kế toán, Quảng cáo) và độ trễ cập nhật."
    },
    {
      "field": "Đối tượng sử dụng Dashboard",
      "detail": "Phân tách rõ cấp CEO (chiến lược), Trưởng bộ phận (chẩn đoán) và Nhân viên (tác nghiệp)."
    },
    {
      "field": "Công cụ BI mục tiêu",
      "detail": "Power BI, Looker Studio, Metabase, Apache Superset hoặc Tableau."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xây dựng Cây chỉ số KPI (Driver Tree) từ trên xuống",
      "actions": [
        "Xác định 1-2 chỉ số North Star cấp công ty (ví dụ: Lợi nhuận gộp, Doanh thu thuần định kỳ) ở gốc cây.",
        "Phân rã toán học thành các nhánh chỉ số dẫn dắt (Ví dụ: Doanh thu = Khách mới * Tỷ lệ chuyển đổi * AOV + Khách cũ * Tần suất mua lại * AOV) để xác định đòn bẩy tăng trưởng."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa Từ điển chỉ số (Metric Dictionary)",
      "actions": [
        "Định nghĩa rõ cho từng KPI: Công thức tính chính xác, Nguồn bảng/cột gốc, Điều kiện lọc (loại trừ đơn hủy/nhân viên test), Đơn vị và Tần suất cập nhật.",
        "Chốt sự đồng thuận định nghĩa giữa các trưởng phòng ban (Kế toán - Kinh doanh - Marketing) để chấm dứt tình trạng 'mỗi phòng một số'."
      ]
    },
    {
      "stepTitle": "Thiết kế phân tầng Dashboard theo 3 cấp độ (Overview - Diagnostic - Detail)",
      "actions": [
        "Tầng 1 (Executive Overview): hiển thị KPI Cards kèm so sánh Target/Kỳ trước và biểu đồ xu hướng chính.",
        "Tầng 2 & 3 (Diagnostic & Detail): cho phép drill-down theo kênh, chi nhánh, nhóm sản phẩm và bảng chi tiết chỉ khi cần điều tra nguyên nhân."
      ]
    },
    {
      "stepTitle": "Lựa chọn loại biểu đồ chuẩn và tối ưu hiệu năng truy vấn",
      "actions": [
        "Áp dụng đúng biểu đồ cho từng mục đích (Line cho xu hướng thời gian, Bar ngang cho xếp hạng, Waterfall cho phân rã lợi nhuận; hạn chế Pie chart quá 4 phần).",
        "Tạo bảng tổng hợp trước (Pre-aggregated tables / Materialized Views) ở tầng database để Dashboard tải dưới 3 giây."
      ]
    },
    {
      "stepTitle": "Kiểm thử số liệu chéo và đào tạo sử dụng",
      "actions": [
        "Đối chiếu ngẫu nhiên 5-10 số liệu trên Dashboard với báo cáo kế toán/ERP gốc trong cùng kỳ thời gian.",
        "Gắn chú thích giải thích công thức (tooltip) ngay trên tiêu đề KPI để người xem mới không hiểu nhầm."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc thiết kế 5 giây: Người điều hành nhìn vào màn hình đầu tiên trong 5 giây phải biết ngay tình hình đang Tốt hay Xấu so với mục tiêu.",
    "Quy tắc phân biệt Lagging vs Leading Indicator: Mỗi chỉ số kết quả (Doanh thu chốt) phải đi kèm ít nhất 1 chỉ số dẫn dắt sớm (Số Lead đạt chuẩn, Tỷ lệ chuyển đổi).",
    "Giới hạn mật độ hiển thị: Tối đa 6-8 thẻ/biểu đồ trên một trang Dashboard điều hành để giữ độ tập trung."
  ],
  "pitfalls": [
    "Đưa quá nhiều chỉ số phù phiếm (Vanity Metrics như tổng lượt xem, tổng tài khoản đăng ký tích lũy) làm lu mờ chỉ số hiệu quả thực chất.",
    "Thiết kế một Dashboard khổng lồ dùng chung cho cả CEO lẫn nhân viên nhập liệu dẫn đến vừa thừa vừa thiếu thông tin.",
    "Viết các phép tính phức tạp trực tiếp trên file BI thay vì đẩy xuống tầng SQL/Warehouse, gây sai lệch giữa các báo cáo khác nhau."
  ],
  "checklist": [
    "Sơ đồ Cây chỉ số KPI (KPI Driver Tree) phân rã toán học đầy đủ từ gốc đến ngọn.",
    "Tài liệu Từ điển chỉ số (Metric Dictionary) có công thức SQL/DAX chuẩn và điều kiện lọc.",
    "Bản thiết kế Wireframe Dashboard 3 tầng (Overview - Diagnostic - Detail).",
    "Biên bản đối soát số liệu khớp 100% với hệ thống nguồn gốc."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
