import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
