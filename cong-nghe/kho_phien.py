"""Bài B · Kho che dữ liệu theo phiên, mở lại được (TODO T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""
from __future__ import annotations

import argparse
import re
import sys

import quet_pii
from quet_pii import quet  # noqa: F401  (ràng buộc 1 đo theo hàm này)


_THE = re.compile(r"<([A-Z_]+)_(\d+)>")


def _vung(van_ban: str) -> list[tuple[int, int, str, str]]:
    """Vị trí (đầu, cuối, loại, giá trị chuẩn) của mọi dữ liệu cá nhân mà quet_pii bắt được, không chồng lấn.

    Dùng đúng các mẫu của quet_pii (ba mẫu gốc và mã khách) để ràng buộc 1 khớp với ``quet``; mã khách viết kiểu
    ``kh 0042`` được chuẩn về ``KH-0042`` để cùng một khách luôn ra cùng một thẻ."""
    ung_vien = [(m.start(), m.end(), loai, m.group(0)) for loai, mau in quet_pii.MAU_GOC.items() for m in mau.finditer(van_ban)]
    ung_vien += [(m.start(), m.end(), "MA_KH", f"KH-{m.group(1)}") for m in quet_pii._MA_KH.finditer(van_ban)]
    ung_vien.sort(key=lambda v: (v[0], -(v[1] - v[0])))
    ra, het = [], -1
    for v in ung_vien:
        if v[0] >= het:
            ra.append(v)
            het = v[1]
    return ra


class KhoPhien:
    """Kho chỉ nằm trong bộ nhớ của tiến trình. Thẻ là số đếm theo phiên và loại, không suy ra được từ giá trị."""

    def __init__(self) -> None:
        self._the: dict[str, dict[tuple[str, str], str]] = {}   # phien -> {(loai, gia_tri): the}
        self._gia: dict[str, dict[str, str]] = {}               # phien -> {the: gia_tri gốc như trong câu}
        self._dem: dict[str, dict[str, int]] = {}               # phien -> {loai: số thẻ đã cấp}

    def _cap(self, phien: str, loai: str, chuan: str, goc: str) -> str:
        bang = self._the.setdefault(phien, {})
        if (loai, chuan) not in bang:
            dem = self._dem.setdefault(phien, {})
            dem[loai] = dem.get(loai, 0) + 1
            the = f"<{loai}_{dem[loai]}>"
            bang[(loai, chuan)] = the
            self._gia.setdefault(phien, {})[the] = goc
        return bang[(loai, chuan)]

    def che(self, phien: str, van_ban: str) -> str:
        """Thay mọi giá trị ``quet(van_ban)`` tìm thấy bằng thẻ dạng ``<LOAI_n>`` (n đếm theo phiên và loại)."""
        phan, truoc = [], 0
        for dau, cuoi, loai, chuan in _vung(van_ban):
            phan.append(van_ban[truoc:dau])
            phan.append(self._cap(phien, loai, chuan, van_ban[dau:cuoi]))
            truoc = cuoi
        phan.append(van_ban[truoc:])
        return "".join(phan)

    def mo(self, phien: str, van_ban: str) -> str:
        """Thay các thẻ của phiên này bằng giá trị gốc; thẻ lạ hoặc thẻ của phiên khác để nguyên."""
        bang = self._gia.get(phien, {})
        return _THE.sub(lambda m: bang.get(m.group(0), m.group(0)), van_ban)

    def dong(self, phien: str) -> None:
        """Xóa mọi ánh xạ của phiên. Gọi khi khách đăng xuất hoặc hết phiên."""
        for bang in (self._the, self._gia, self._dem):
            bang.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
