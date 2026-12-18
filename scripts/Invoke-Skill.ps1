<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-foreign-contractor-01ntnn.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-foreign-contractor-01ntnn'
)

$ErrorActionPreference = 'Stop'
$SkillId = '043'
$SkillSlug = 'tax-foreign-contractor-01ntnn'
$RepoUrl = 'https://github.com/vbc-official/tax-foreign-contractor-01ntnn.git'

$RequiredInputs = @(
    @{ Field = 'Hợp đồng / Invoice nước ngoài'; Detail = 'Nội dung dịch vụ (quảng cáo, phần mềm, bản quyền, dịch vụ thông thường), điều khoản giá NET hay GROSS.' },
    @{ Field = 'Trạng thái đăng ký thuế của NCCNN'; Detail = 'Kiểm tra nhà cung cấp nước ngoài có nằm trong danh sách đã tự kê khai nộp thuế trực tiếp tại Cổng NCCNN (etaxvn.gdt.gov.vn) hay chưa.' },
    @{ Field = 'Chứng từ thanh toán quốc tế'; Detail = 'Lệnh chuyển tiền (T/T), sao kê thẻ tín dụng công ty và ngày thanh toán thực tế.' },
    @{ Field = 'Hồ sơ Hiệp định tránh đánh thuế 2 lần'; Detail = 'Giấy chứng nhận cư trú (COR) nếu xin miễn/giảm thuế TNDN theo Hiệp định DTA (nếu có).' }
)
$Checklist = @(
    'Bảng tính quy đổi doanh thu NET/GROSS và xác định tỷ lệ GTGT/TNDN từng hợp đồng.',
    'Tờ khai 01/NTNN (XML/PDF) nộp đúng hạn (10 ngày hoặc ngày 20 tháng sau).',
    'Giấy nộp tiền NSNN (đúng tiểu mục GTGT nộp thay và TNDN nộp thay) làm chứng từ khấu trừ trên 01/GTGT.',
    'Bộ hồ sơ chứng từ thanh toán quốc tế, Invoice và tra cứu trạng thái NCCNN.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Tính và kê khai Thuế Nhà thầu nước ngoài 01/NTNN (Ads, Cloud, SaaS)'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
