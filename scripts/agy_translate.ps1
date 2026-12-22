# Dịch một cuốn sách của Ludo Lab bằng Antigravity CLI (agy) trên Windows, chạy trong PowerShell.
# Bản PowerShell của agy_translate.sh: tải các phần nguồn <tiền tố>-NN.txt và prompt.md từ repo, gọi `agy -p` cho từng phần;
# agy tự ghi bản dịch ra <tiền tố>-NN.vi.raw.md. Phần nào đã có bản dịch thì bỏ qua, nên chạy lại được để dịch tiếp.
# Dùng:  powershell -ExecutionPolicy Bypass -File agy_translate.ps1 <thư mục trong translations/> <tiền tố> <số phần> [từ phần] [đến phần]
# Ví dụ: powershell -ExecutionPolicy Bypass -File agy_translate.ps1 game-based-learning gbl 8
param([Parameter(Mandatory=$true)][string]$Dir, [Parameter(Mandatory=$true)][string]$Pre, [Parameter(Mandatory=$true)][int]$N,
      [int]$From = 1, [int]$To = 0)
$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = New-Object System.Text.UTF8Encoding $false   # gửi prompt tiếng Việt qua stdin đúng UTF-8
if ($To -le 0) { $To = $N }
if (-not (Get-Command agy -ErrorAction SilentlyContinue)) { Write-Host "Khong thay lenh agy. Cai Antigravity CLI roi chay 'agy' mot lan de dang nhap."; exit 1 }
$raw = "https://raw.githubusercontent.com/alexchristine/ludo-books/main/translations/$Dir"
New-Item -ItemType Directory -Force -Path $Dir | Out-Null
Set-Location $Dir
try { Invoke-WebRequest -UseBasicParsing "$raw/prompt.md" -OutFile prompt.md } catch { if (-not (Test-Path prompt.md)) { Write-Host "Không tải được prompt.md"; exit 1 }; Write-Host "Dùng prompt.md có sẵn trong thư mục." }
for ($i = 1; $i -le $N; $i++) {
  $k = "{0}-{1:D2}" -f $Pre, $i
  if (-not (Test-Path "$k.txt") -or (Get-Item "$k.txt").Length -eq 0) { Invoke-WebRequest -UseBasicParsing "$raw/$k.txt" -OutFile "$k.txt" }
}
Write-Host "Da tai $N phan nguon vao $(Get-Location). Bat dau dich phan $From den $To..."
$prompt = Get-Content -Raw -Encoding UTF8 prompt.md
$ErrorActionPreference = "Continue"   # PowerShell 5 coi dòng stderr của agy là lỗi; không dừng script vì vậy
for ($i = $From; $i -le $To; $i++) {
  $k = "{0}-{1:D2}" -f $Pre, $i
  if ((Test-Path "$k.vi.raw.md") -and (Get-Item "$k.vi.raw.md").Length -gt 0) { Write-Host "  ${k}: da co, bo qua"; continue }
  Write-Host "-> Dang dich $k ($(Get-Date -Format HH:mm))"
  $msg = "$prompt`n`nFile nguồn: $k.txt (trong thư mục hiện tại)`nFile đích: $k.vi.raw.md (ghi đè nếu có). Tên phần: $k`nHãy đọc file nguồn, dịch toàn bộ và ghi bản dịch vào file đích. Khi xong, chỉ trả lời: XONG $k"
  # Toàn bộ yêu cầu ghi vào file _task-<phần>.md; agy chỉ nhận một câu lệnh ngắn một dòng, không dấu ngoặc kép,
  # vì trên Windows agy là tệp .cmd: tham số dài nhiều dòng bị tách, còn stdin thì agy -p không đọc.
  [System.IO.File]::WriteAllText((Join-Path (Get-Location) "_task-$k.md"), $msg, (New-Object System.Text.UTF8Encoding $false))
  $short = "Read the file _task-$k.md in the current folder and carry out every instruction in it exactly. Write the translation to $k.vi.raw.md. When done, reply only: DONE $k"
  & agy --dangerously-skip-permissions -p $short 2>&1 | Tee-Object -FilePath "_log-$k.txt"
  if ((Test-Path "$k.vi.raw.md") -and (Get-Item "$k.vi.raw.md").Length -gt 0) {
    $a = (Select-String -Path "$k.vi.raw.md" -Pattern '^\[\d+\]').Count; $b = (Select-String -Path "$k.txt" -Pattern '^\[\d+\]').Count
    Write-Host "  ${k}: xong ($a doan / nguon $b)"
  } else { Write-Host "  ${k}: CHUA co ban dich. Xem loi trong _log-$k.txt; chay lai de thu lan nua" }
}
$done = (Get-ChildItem "$Pre-*.vi.raw.md" -ErrorAction SilentlyContinue | Measure-Object).Count
Write-Host "Hoan tat: $done/$N phan co ban dich, trong $(Get-Location)"
