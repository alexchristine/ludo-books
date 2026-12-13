"""Sửa tự động dùng chung cho các bản dịch: chính tả, thuật ngữ, link bị Gemini đổi."""
import re, urllib.parse


def fix(t):
    t = re.sub(r'\(https://www\.google\.com/search\?q=([^)\s]+)\)', lambda m: '(' + urllib.parse.unquote(m.group(1)) + ')', t)  # Gemini đổi link mailto thành link tìm kiếm khi chép
    for a, b in [('khóa', 'khoá'), ('Khóa', 'Khoá'), ('hóa', 'hoá'), ('Hóa', 'Hoá'), ('tùy', 'tuỳ'), ('Tùy', 'Tuỳ'), ('thúy', 'thuý'), ('hòa', 'hoà'), ('Hòa', 'Hoà'), ('họa', 'hoạ'), ('Họa', 'Hoạ'), ('thỏa', 'thoả'), ('xóa', 'xoá'), ('Xóa', 'Xoá'), ('lòa', 'loà'), ('tòa', 'toà'), ('khỏe', 'khoẻ'), ('quý', 'quý'), ('tựa game', 'game'), ('Tựa game', 'Game'), ('mỹ cảm', 'thẩm mỹ'), ('Mỹ cảm', 'Thẩm mỹ'), ('Thông báo của khoá học', 'Thông báo khoá học'), ('Black Diamond', 'Kim cương đen'), ('Blue Square', 'Ô vuông xanh dương'), ('Green Circle', 'Vòng tròn xanh lá'), ('*Chess*', 'cờ vua'), ('*Basketball*', 'bóng rổ'), ('*Go*', 'cờ vây')]:
        t = t.replace(a, b)
    t = re.sub(r'(^|[.!?:]\s+|- )(cờ|bóng) ', lambda m: m.group(1) + m.group(2).capitalize() + ' ', t)
    return t
