#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="043"
SKILL_SLUG="tax-foreign-contractor-01ntnn"
REPO_URL="https://github.com/vbc-official/tax-foreign-contractor-01ntnn.git"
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
  printf '  - %s: %s\n' "Hợp đồng / Invoice nước ngoài" "Nội dung dịch vụ (quảng cáo, phần mềm, bản quyền, dịch vụ thông thường), điều khoản giá NET hay GROSS."
  printf '  - %s: %s\n' "Trạng thái đăng ký thuế của NCCNN" "Kiểm tra nhà cung cấp nước ngoài có nằm trong danh sách đã tự kê khai nộp thuế trực tiếp tại Cổng NCCNN (etaxvn.gdt.gov.vn) hay chưa."
  printf '  - %s: %s\n' "Chứng từ thanh toán quốc tế" "Lệnh chuyển tiền (T/T), sao kê thẻ tín dụng công ty và ngày thanh toán thực tế."
  printf '  - %s: %s\n' "Hồ sơ Hiệp định tránh đánh thuế 2 lần" "Giấy chứng nhận cư trú (COR) nếu xin miễn/giảm thuế TNDN theo Hiệp định DTA (nếu có)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tính quy đổi doanh thu NET/GROSS và xác định tỷ lệ GTGT/TNDN từng hợp đồng."
  printf '%s\n' "2. [ ] Tờ khai 01/NTNN (XML/PDF) nộp đúng hạn (10 ngày hoặc ngày 20 tháng sau)."
  printf '%s\n' "3. [ ] Giấy nộp tiền NSNN (đúng tiểu mục GTGT nộp thay và TNDN nộp thay) làm chứng từ khấu trừ trên 01/GTGT."
  printf '%s\n' "4. [ ] Bộ hồ sơ chứng từ thanh toán quốc tế, Invoice và tra cứu trạng thái NCCNN."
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
