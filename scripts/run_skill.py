#!/usr/bin/env python3
"""Python runner and input validator for tax-foreign-contractor-01ntnn."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "043",
  "slug": "tax-foreign-contractor-01ntnn",
  "title": "Tính và kê khai Thuế Nhà thầu nước ngoài 01/NTNN (Ads, Cloud, SaaS)",
  "description": "Xác định nghĩa vụ, tính toán chính xác thuế GTGT và thuế TNDN (theo phương pháp trực tiếp/tỷ lệ) cho các hợp đồng với nhà thầu nước ngoài (Facebook/Meta, Google Ads, AWS, SaaS, bản quyền phần mềm, tư vấn) và lập tờ khai 01/NTNN.",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Hợp đồng / Invoice nước ngoài",
      "detail": "Nội dung dịch vụ (quảng cáo, phần mềm, bản quyền, dịch vụ thông thường), điều khoản giá NET hay GROSS."
    },
    {
      "field": "Trạng thái đăng ký thuế của NCCNN",
      "detail": "Kiểm tra nhà cung cấp nước ngoài có nằm trong danh sách đã tự kê khai nộp thuế trực tiếp tại Cổng NCCNN (etaxvn.gdt.gov.vn) hay chưa."
    },
    {
      "field": "Chứng từ thanh toán quốc tế",
      "detail": "Lệnh chuyển tiền (T/T), sao kê thẻ tín dụng công ty và ngày thanh toán thực tế."
    },
    {
      "field": "Hồ sơ Hiệp định tránh đánh thuế 2 lần",
      "detail": "Giấy chứng nhận cư trú (COR) nếu xin miễn/giảm thuế TNDN theo Hiệp định DTA (nếu có)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra đối tượng và trường hợp NCCNN tự nộp thuế",
      "actions": [
        "Tra cứu trên Cổng thông tin điện tử Tổng cục Thuế xem NCCNN (Google, Meta, TikTok, Apple...) đã đăng ký nộp thuế trực tiếp với giao dịch B2B chưa.",
        "Nếu NCCNN chưa tự nộp cho giao dịch B2B (hoặc yêu cầu bên VN khấu trừ nộp thay theo hợp đồng), doanh nghiệp Việt Nam bắt buộc phải khấu trừ, kê khai và nộp thay 01/NTNN."
      ]
    },
    {
      "stepTitle": "Phân loại tỷ lệ % thuế GTGT và thuế TNDN theo bản chất dịch vụ",
      "actions": [
        "Dịch vụ thông thường / Quảng cáo số / Cloud / SaaS (không phải bản quyền phần mềm): GTGT 5%, TNDN 5%.",
        "Tiền bản quyền (Royalty): GTGT Không chịu thuế (phần mềm) hoặc 5% (bản quyền khác), TNDN 10%. Thương mại cung cấp hàng hóa kèm dịch vụ: áp dụng tỷ lệ tương ứng hoặc tách giá trị."
      ]
    },
    {
      "stepTitle": "Quy đổi doanh thu tính thuế (trường hợp giá NET vs GROSS)",
      "actions": [
        "Nếu hợp đồng giá GROSS (thuế nằm trong giá): Doanh thu tính thuế TNDN = Giá hợp đồng; Thuế TNDN = Giá HĐ x Tỷ lệ TNDN; Doanh thu tính thuế GTGT = Giá HĐ; Thuế GTGT = Giá HĐ x Tỷ lệ GTGT.",
        "Nếu hợp đồng giá NET (DN Việt Nam gánh thuế): Quy đổi theo công thức nối tiếp: Doanh thu tính TNDN = Doanh thu NET / (1 - Tỷ lệ TNDN); Doanh thu tính GTGT = Doanh thu tính TNDN / (1 - Tỷ lệ GTGT)."
      ]
    },
    {
      "stepTitle": "Lập Tờ khai 01/NTNN và nộp thuế đúng thời hạn",
      "actions": [
        "Kê khai theo từng lần phát sinh (nộp trong vòng 10 ngày kể từ ngày thanh toán) hoặc đăng ký kê khai theo tháng (nộp chậm nhất ngày 20 tháng sau).",
        "Nộp tiền thuế GTGT nộp thay (tiểu mục 1701) và thuế TNDN nộp thay (tiểu mục 1052)."
      ]
    },
    {
      "stepTitle": "Hạch toán khấu trừ GTGT đầu vào và chi phí được trừ TNDN",
      "actions": [
        "Chứng từ nộp thuế GTGT thay nhà thầu nước ngoài là căn cứ để kê khai khấu trừ thuế GTGT đầu vào trên tờ khai 01/GTGT kỳ tương ứng.",
        "Nếu hợp đồng thỏa thuận giá NET (bên VN chịu thuế), phần thuế nhà thầu nộp thay được tính vào chi phí được trừ khi tính thuế TNDN."
      ]
    }
  ],
  "rules": [
    "Công thức quy đổi giá NET (GTGT 5%, TNDN 5%): Doanh thu tính TNDN = NET / (1 - 0,05); Doanh thu tính GTGT = Doanh thu tính TNDN / (1 - 0,05).",
    "Công thức tính thuế (Phương pháp trực tiếp): Thuế TNDN = Doanh thu tính TNDN x Tỷ lệ TNDN; Thuế GTGT = Doanh thu tính GTGT x Tỷ lệ GTGT.",
    "Thuế GTGT nộp thay nhà thầu nước ngoài được khấu trừ đầu vào trên 01/GTGT nếu phục vụ SXKD chịu thuế GTGT."
  ],
  "pitfalls": [
    "Thanh toán chi phí quảng cáo Facebook/Google bằng thẻ tín dụng cá nhân hoặc công ty nhưng không kê khai 01/NTNN và không kiểm tra hóa đơn có thuế hay chưa, dẫn đến bị loại toàn bộ chi phí quảng cáo và truy thu thuế nhà thầu.",
    "Tính nhầm công thức giá NET bằng cách lấy trực tiếp Giá NET x 5% mà không thực hiện phép chia quy đổi (1 - tỷ lệ %).",
    "Nhầm lẫn giữa phí dịch vụ phần mềm SaaS (TNDN 5%) và tiền bản quyền chuyển giao quyền sử dụng (TNDN 10%)."
  ],
  "checklist": [
    "Bảng tính quy đổi doanh thu NET/GROSS và xác định tỷ lệ GTGT/TNDN từng hợp đồng.",
    "Tờ khai 01/NTNN (XML/PDF) nộp đúng hạn (10 ngày hoặc ngày 20 tháng sau).",
    "Giấy nộp tiền NSNN (đúng tiểu mục GTGT nộp thay và TNDN nộp thay) làm chứng từ khấu trừ trên 01/GTGT.",
    "Bộ hồ sơ chứng từ thanh toán quốc tế, Invoice và tra cứu trạng thái NCCNN."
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
