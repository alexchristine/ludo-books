#!/usr/bin/env bash
# Dịch một cuốn sách của Ludo Lab bằng Antigravity CLI (agy), chạy trên máy của người dịch.
# Tải các phần nguồn <tiền tố>-NN.txt và prompt.md từ repo, gọi `agy -p` cho từng phần; agy tự ghi bản dịch ra
# <tiền tố>-NN.vi.raw.md (không đọc stdout vì agy -p bỏ stdout khi không phải terminal). Phần nào đã có bản dịch thì bỏ qua,
# nên có thể chạy lại để dịch tiếp các phần còn thiếu.
# Dùng: bash agy_translate.sh <thư mục trong translations/> <tiền tố> <số phần> [số phần chạy song song, mặc định 1]
# Mặc định chạy tuần tự ở tiền cảnh, vì agy -p có thể treo hoặc mất đầu ra khi không gắn với terminal.
# Ví dụ: bash agy_translate.sh hopes-and-fears-for-art hf 16
# Chia việc cho hai máy: đặt FROM và TO để chỉ dịch một khoảng phần, ví dụ máy thứ hai dịch từ phần 22 đến hết:
#   FROM=22 bash agy_translate.sh aesthetical-essays ae 42
set -u
DIR="$1"; PRE="$2"; N="$3"; PAR="${4:-1}"; FROM="${FROM:-1}"; TO="${TO:-$N}"
RAW="https://raw.githubusercontent.com/alexchristine/ludo-books/main/translations/$DIR"
command -v agy >/dev/null || { echo "Không thấy lệnh agy. Cài Antigravity CLI rồi chạy 'agy' một lần để đăng nhập."; exit 1; }
mkdir -p "$DIR" && cd "$DIR" || exit 1
if curl -fsSL "$RAW/prompt.md" -o prompt.md.tmp 2>/dev/null; then mv prompt.md.tmp prompt.md; else rm -f prompt.md.tmp; [ -s prompt.md ] || { echo "Không tải được prompt.md"; exit 1; }; echo "Dùng prompt.md có sẵn trong thư mục."; fi
for i in $(seq -f "%02g" 1 "$N"); do
  [ -s "$PRE-$i.txt" ] || curl -fsSL "$RAW/$PRE-$i.txt" -o "$PRE-$i.txt" || { echo "Không tải được $PRE-$i.txt"; exit 1; }
done
echo "Đã tải $N phần nguồn vào $(pwd). Bắt đầu dịch phần $FROM đến $TO, mỗi lượt $PAR phần..."
run_one() {
  local k="$PRE-$1"
  [ -s "$k.vi.raw.md" ] && { echo "  $k: đã có, bỏ qua"; return; }
  agy --dangerously-skip-permissions -p "$(cat prompt.md)

File nguồn: $k.txt (trong thư mục hiện tại)
File đích: $k.vi.raw.md (ghi đè nếu có). Tên phần: $k
Hãy đọc file nguồn, dịch toàn bộ và ghi bản dịch vào file đích. Khi xong, chỉ trả lời: XONG $k"
  if [ -s "$k.vi.raw.md" ]; then echo "  $k: xong ($(grep -c '^\[[0-9]*\]' "$k.vi.raw.md") đoạn / nguồn $(grep -c '^\[[0-9]*\]' "$k.txt"))"; else echo "  $k: CHƯA có bản dịch, chạy lại để thử lần nữa"; fi
}
for i in $(seq -f "%02g" "$FROM" "$TO"); do
  echo "→ Đang dịch $PRE-$i ($(date +%H:%M))"
  if [ "$PAR" -gt 1 ]; then
    run_one "$i" &
    while [ "$(jobs -rp | wc -l)" -ge "$PAR" ]; do sleep 2; done
  else
    run_one "$i"
  fi
done
wait
done_n=$(ls "$PRE"-*.vi.raw.md 2>/dev/null | wc -l | tr -d ' ')
echo "Hoàn tất: $done_n/$N phần có bản dịch, trong $(pwd)"
[ "$done_n" -lt "$N" ] && echo "Chạy lại đúng lệnh này để dịch tiếp các phần còn thiếu."
