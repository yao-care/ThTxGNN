#!/usr/bin/env python3
"""藥物頁「## การทดลองทางคลินิกที่ขึ้นทะเบียนในประเทศไทย」（在地試驗表）的薄殼（ThTxGNN，2026-12-25 建；30 站第一個試點站）。

共用程式在母 repo .claude/local_trials_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/），
為什麼要有這個區塊、跟既有「หลักฐานจากการทดลองทางคลินิก」有什麼不同，都寫在那支的檔頭。
本檔只放本站差異：國別代碼（CTG 的 LocationCountry）、泰文字樣、插入位置、紀錄 id 前綴。

泰文不用句號、以空白分句；試驗標題與試驗機構名**照 ClinicalTrials.gov 原文，不翻譯**。

用法（repo 根目錄）：
  python3 scripts/build_local_trials.py                 # 查 CTG、寫索引與查核紀錄（接著跑 scripts/apply_drug_reviews.py）
  python3 scripts/build_local_trials.py --dry-run       # 只查、只印數字
  python3 scripts/build_local_trials.py --check         # gate 用（不連網）
  python3 scripts/build_local_trials.py --check-online   # 重查 CTG，確認索引（含「沒有試驗」的頁）仍然成立
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_trials_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_trials_lib as L  # noqa: E402

COUNTRY = "Thailand"          # CTG AREA[LocationCountry] 的值
HEADING = "## การทดลองทางคลินิกที่ขึ้นทะเบียนในประเทศไทย"
BEFORE = [r"^## ข้อมูลการวางจำหน่ายในประเทศไทย\b", r"^## ข้อพิจารณาด้านความปลอดภัย\b",
          r"^## สรุปและขั้นตอนถัดไป\b", r"^## บันทึกการตรวจสอบ\b", r"^## ข้อจำกัดความรับผิดชอบ\b"]

TEXT = {
    "country": "ประเทศไทย",
    "cols": ["หมายเลขทะเบียน", "ชื่อการทดลอง", "ระยะ", "สถานะ", "จำนวนผู้เข้าร่วม",
             "สถานที่วิจัยในประเทศไทย", "ช่วงเวลา"],
    "lead": ("ตารางนี้แสดงการทดลองทางคลินิกแบบมีการแทรกแซง (interventional) ที่ขึ้นทะเบียนใน ClinicalTrials.gov "
             "ซึ่งระบุ {drug} เป็นสิ่งที่ศึกษา และมีสถานที่วิจัยอย่างน้อยหนึ่งแห่งใน{country} "
             "ตารางนี้ต่างจากหัวข้อ “หลักฐานจากการทดลองทางคลินิก” ในหน้านี้ ซึ่งกล่าวถึงการทดลองของข้อบ่งใช้ที่โมเดลคาดการณ์ "
             "โดยไม่จำกัดประเทศ ส่วนตารางนี้ตอบคำถามว่ายานี้มีการทดลองที่ขึ้นทะเบียนใน{country}หรือไม่ "
             "ชื่อการทดลองและชื่อสถานที่วิจัยคัดลอกจากข้อมูลที่ขึ้นทะเบียนไว้ ไม่ได้แปล "
             "การขึ้นทะเบียนการทดลองไม่ใช่หลักฐานว่ายาได้ผลกับข้อบ่งใช้นั้น "
             "และไม่เปลี่ยนระดับหลักฐานหรือข้อเสนอแนะในหน้านี้"),
    "fac_sep": " · ",   # 分隔符用「·」：CTG 的 facility 名稱本身含「;」與「 / 」（例「Chulalongkorn Univ Hosp / HIV / NAT Rsch Collab」），2026-12-25 對 953 個機構名實測「·」0 次
    "fac_more": " และอีก {n} แห่ง",
    "tail": ("แหล่งที่มา: ClinicalTrials.gov (ตัวกรอง AREA[LocationCountry]Thailand AND AREA[StudyType]INTERVENTIONAL) "
             "พบ {total} รายการ แสดงในตาราง {shown} รายการ เรียงตามระยะการทดลองและจำนวนผู้เข้าร่วม "
             "ตรวจสอบเมื่อ {accessed}"),
    "summary": "การทดลองที่ขึ้นทะเบียนใน{country} {n} รายการ (คัดจาก ClinicalTrials.gov ตามประเทศของสถานที่วิจัย)",
    "finding": ("在地差異化（2026-12-25 用戶決定）：本站沒有可程式取得的在地仿單，差異化靠 CTG 國別篩選的在地試驗表。"
                "只收本藥是介入、而且至少一個試驗機構在泰國的登記試驗；欄位照登錄原文、不翻譯，不寫 AI 的結論。"
                "模型預測、證據等級與其他正文不動。"),
    "note": ("ตารางนี้แสดงเฉพาะข้อมูลที่ขึ้นทะเบียนไว้ การขึ้นทะเบียนไม่ใช่หลักฐานว่ายาได้ผล "
             "และไม่มีการเปลี่ยนระดับหลักฐานในหน้านี้"),
}

CFG = L.Cfg(ROOT, "th", COUNTRY, HEADING, BEFORE, TEXT)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
