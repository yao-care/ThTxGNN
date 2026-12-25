#!/usr/bin/env python3
"""藥物頁「## สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย」（程式產生的在地事實表）的薄殼（ThTxGNN，2026-12-25 建）。

共用程式在母 repo .claude/local_facts_table_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/）。
不需要任何新來源：資料全部來自 snapshots/th_licenses.json.gz 的 drugs[<頁>].local
（scripts/build_license_snapshot.py 產生快照時依證據包 thaifda.records 數出來的分布）。

本站放哪些欄（只放快照真的有的，不推測；證據包 Thai FDA pertento 紀錄的欄位）：
  dosage_form      รูปแบบยา（อย. 原文，32–43 種寫法）
  legal_category   ประเภทยาตามกฎหมาย（ยาอันตราย／ยาควบคุมพิเศษ／ยาสามัญประจำบ้าน…）＝泰國專有的法定藥品分類，別站沒有
  kind             ประเภทสูตร（ยาเดี่ยว／สูตรผสม，證據包既有欄位，跟事實層 single_total 同一套判定）
  license_holder   ผู้รับอนุญาต（泰國公司名，原文）
沒有放的欄：manufacturer、approval_date、expiry_date（pertento 紀錄幾乎全空，2026-12-25 量測）。

用法：python3 scripts/build_local_facts_table.py [--dry-run] [--refresh] [--check]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_facts_table_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_facts_table_lib as L  # noqa: E402

SOURCE_RECORDS = "Thai FDA pertento"       # 只數這個來源的紀錄（NLEM 紀錄沒有許可證號）
HEADING = "## สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย"
BEFORE = [r"^## ข้อพิจารณาด้านความปลอดภัย\b", r"^## สรุปและขั้นตอนถัดไป\b",
          r"^## บันทึกการตรวจสอบ\b", r"^## ข้อจำกัดความรับผิดชอบ\b"]
FIELDS = [("dosage_form", "รูปแบบยา", 8),
          ("legal_category", "ประเภทยาตามกฎหมาย", 9),
          ("kind", "ประเภทสูตร", 2),
          ("license_holder", "ผู้รับอนุญาต", 5)]

TEXT = {
    "country": "ประเทศไทย",
    "cols": ["หมวด", "รายการ (ตามต้นฉบับของ อย.)", "จำนวนทะเบียนที่ยังมีผล"],
    "lead": ("ตารางนี้สร้างโดยโปรแกรมจากข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) ที่ใช้ในรายงานนี้ "
             "ข้อมูลของ {drug} มีทะเบียนตำรับยา {total} รายการ ยังมีผล {valid} รายการ และยกเลิกแล้ว {cancelled} รายการ "
             "ตัวเลขในตารางนับเฉพาะทะเบียนที่ยังมีผล ข้อความในคอลัมน์รายการคัดลอกจากต้นฉบับของ อย. ไม่ได้แปล"),
    "other": "อื่น ๆ อีก {n} รายการ",
    "names": {"single": "ยาเดี่ยว", "combo": "สูตรผสม"},
    "tail": ("แหล่งที่มา: ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (pertento) ตามข้อมูลที่ใช้ในรายงานนี้ "
             "นับจากทะเบียนที่ยังมีผล {valid} รายการ โปรแกรมคำนวณใหม่ทุกครั้งที่ข้อมูลทะเบียนเปลี่ยน "
             "ตรวจสอบเมื่อ {accessed}"),
    "summary": "สรุปข้อเท็จจริงของทะเบียนตำรับยาใน{country} (นับจากทะเบียนที่ยังมีผล {valid} รายการ)",
    "finding": ("在地差異化（2026-12-25 用戶決定）：把頁面上 AI 寫的在地敘述換成程式產生、可重算的在地事實表；"
                "資料全部來自本站許可證快照（劑型、法定藥品分類、單方／複方、持證商的分布，只數現行有效的許可證），"
                "不需要新來源。模型預測、證據等級與其他正文不動。"),
    "note": ("ตัวเลขในตารางนับจากข้อมูลทะเบียนตำรับยาที่ใช้ในรายงานนี้ "
             "และโปรแกรมคำนวณใหม่ทุกครั้งที่ข้อมูลเปลี่ยน"),
    "source": {"title": "ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)",
               "url": "https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx"},
}

CFG = L.Cfg(ROOT, "th", HEADING, BEFORE, TEXT, FIELDS, source=SOURCE_RECORDS)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
