#!/usr/bin/env python3
"""Python runner and input validator for aia-executive-bi-kpi-tree."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
