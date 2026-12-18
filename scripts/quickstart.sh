#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="458"
SKILL_SLUG="aia-executive-bi-kpi-tree"
REPO_URL="https://github.com/vbc-official/aia-executive-bi-kpi-tree.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Mô hình kinh doanh & Mục tiêu chiến lược" "Ngành nghề (Bán lẻ, TMĐT, SaaS, Dịch vụ B2B) và 3 mục tiêu trọng tâm trong 6-12 tháng tới."
  printf '  - %s: %s\n' "Danh sách bảng dữ liệu hiện có" "Các nguồn dữ liệu đang có sẵn (Đơn hàng, Kho, CRM, Kế toán, Quảng cáo) và độ trễ cập nhật."
  printf '  - %s: %s\n' "Đối tượng sử dụng Dashboard" "Phân tách rõ cấp CEO (chiến lược), Trưởng bộ phận (chẩn đoán) và Nhân viên (tác nghiệp)."
  printf '  - %s: %s\n' "Công cụ BI mục tiêu" "Power BI, Looker Studio, Metabase, Apache Superset hoặc Tableau."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Sơ đồ Cây chỉ số KPI (KPI Driver Tree) phân rã toán học đầy đủ từ gốc đến ngọn."
  printf '%s\n' "2. [ ] Tài liệu Từ điển chỉ số (Metric Dictionary) có công thức SQL/DAX chuẩn và điều kiện lọc."
  printf '%s\n' "3. [ ] Bản thiết kế Wireframe Dashboard 3 tầng (Overview - Diagnostic - Detail)."
  printf '%s\n' "4. [ ] Biên bản đối soát số liệu khớp 100% với hệ thống nguồn gốc."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
