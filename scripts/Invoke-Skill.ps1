<#
.SYNOPSIS
PowerShell runner for standalone skill repository aia-executive-bi-kpi-tree.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/aia-executive-bi-kpi-tree'
)

$ErrorActionPreference = 'Stop'
$SkillId = '458'
$SkillSlug = 'aia-executive-bi-kpi-tree'
$RepoUrl = 'https://github.com/vbc-official/aia-executive-bi-kpi-tree.git'

$RequiredInputs = @(
    @{ Field = 'Mô hình kinh doanh & Mục tiêu chiến lược'; Detail = 'Ngành nghề (Bán lẻ, TMĐT, SaaS, Dịch vụ B2B) và 3 mục tiêu trọng tâm trong 6-12 tháng tới.' },
    @{ Field = 'Danh sách bảng dữ liệu hiện có'; Detail = 'Các nguồn dữ liệu đang có sẵn (Đơn hàng, Kho, CRM, Kế toán, Quảng cáo) và độ trễ cập nhật.' },
    @{ Field = 'Đối tượng sử dụng Dashboard'; Detail = 'Phân tách rõ cấp CEO (chiến lược), Trưởng bộ phận (chẩn đoán) và Nhân viên (tác nghiệp).' },
    @{ Field = 'Công cụ BI mục tiêu'; Detail = 'Power BI, Looker Studio, Metabase, Apache Superset hoặc Tableau.' }
)
$Checklist = @(
    'Sơ đồ Cây chỉ số KPI (KPI Driver Tree) phân rã toán học đầy đủ từ gốc đến ngọn.',
    'Tài liệu Từ điển chỉ số (Metric Dictionary) có công thức SQL/DAX chuẩn và điều kiện lọc.',
    'Bản thiết kế Wireframe Dashboard 3 tầng (Overview - Diagnostic - Detail).',
    'Biên bản đối soát số liệu khớp 100% với hệ thống nguồn gốc.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết kế Cây chỉ số KPI và Dashboard quản trị điều hành doanh nghiệp (BI)'
            Category = 'AI Agent, Tự động hóa & BI Dữ liệu'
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
