---
layout: default
title: Loperamide
parent: เฉพาะการคาดการณ์ (L5)
nav_order: 99
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Loperamide: ข้อบ่งใช้ใหม่ที่คาดการณ์ เยื่อบุตาอักเสบติดต่อเฉียบพลัน (acute contagious conjunctivitis) (ระดับหลักฐาน L5) ข้อบ่งใช้เดิม: ท้องเสีย"
monitor_inn: "Loperamide"
predicted_indications: ["acute contagious conjunctivitis", "amebic dysentery", "conjunctivitis", "gastroduodenitis", "pseudomembranous conjunctivitis", "chronic follicular conjunctivitis", "serous conjunctivitis except viral", "conjunctival folliculosis", "parasitic conjunctivitis", "Angelucci syndrome"]
---

# Loperamide
{: .fs-9 }

ระดับหลักฐาน: **L5** | ข้อบ่งใช้ที่คาดการณ์: **10** รายการ
{: .fs-6 .fw-300 }

---

## สารบัญ
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## รายงานการประเมินโดยเภสัชกร

</div>

## Loperamide: จากท้องเสียสู่เยื่อบุตาอักเสบติดต่อเฉียบพลัน
{: .text-alpha }

## สรุปสั้นๆ

Loperamide เดิมใช้รักษาอาการท้องเสีย โมเดล TxGNN คาดการณ์ว่าอาจมีผลต่อ **เยื่อบุตาอักเสบติดต่อเฉียบพลัน (acute contagious conjunctivitis)** แต่ปัจจุบัน **ยังไม่มีการทดลองทางคลินิกและวรรณกรรมสนับสนุน** ถือเป็นการทำนายจากโมเดลเพียงอย่างเดียว

## ภาพรวมฉบับย่อ

| รายการ | เนื้อหา |
|------|------|
| ข้อบ่งใช้เดิม | ท้องเสีย |
| ข้อบ่งใช้ใหม่ที่ทำนาย | เยื่อบุตาอักเสบติดต่อเฉียบพลัน (acute contagious conjunctivitis) |
| คะแนนการทำนาย TxGNN | 0.9997 |
| ระดับหลักฐาน | L5 |
| สถานะการวางจำหน่ายในไทย | วางจำหน่าย (ทะเบียนที่ยังมีผล 31 จาก 216 รายการ) |
| จำนวนทะเบียนตำรับยา | 216 รายการ (ยังมีผล 31) |
| คำแนะนำในการตัดสินใจ | Hold |

## ทำไมการคาดการณ์นี้จึงสมเหตุสมผล?

ตามหัวข้อ “Mechanism of Action” ในเอกสารกำกับยาที่ได้รับอนุมัติจาก FDA สหรัฐอเมริกา (Prescribing Information) ของ Loperamide (คำแปลอย่างไม่เป็นทางการ): “การศึกษาในหลอดทดลองและในสัตว์แสดงให้เห็นว่า loperamide hydrochloride ชนิดแคปซูลออกฤทธิ์โดยการทำให้การเคลื่อนไหวของลำไส้ช้าลงและโดยการมีผลต่อการเคลื่อนที่ของน้ำและอิเล็กโทรไลต์ผ่านลำไส้ Loperamide จับกับตัวรับโอปิเอตในผนังลำไส้” ต้นฉบับภาษาอังกฤษ: "In vitro and animal studies show that loperamide hydrochloride capsules act by slowing intestinal motility and by affecting water and electrolyte movement through the bowel. Loperamide binds to the opiate receptor in the gut wall." ([DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b) ฉบับวันที่ 2026-07-09 เข้าถึงเมื่อ 2026-11-19) ตามข้อมูลที่ทราบ Loperamide เป็นยากระตุ้นตัวรับ mu-opioid ที่ออกฤทธิ์เป็นหลักที่เส้นประสาทในผนังลำไส้ ช่วยลดการเคลื่อนไหวและการหลั่งของลำไส้ จึงมีประสิทธิผลในการรักษาท้องเสีย

ไม่พบกลไกที่สมเหตุสมผลที่เชื่อมยานี้กับการอักเสบติดเชื้อของเยื่อบุตา คะแนนสูงของโมเดล TxGNN (deep learning) น่าจะสะท้อนความคล้ายคลึงระหว่างโรคที่เกี่ยวข้องกันซึ่งโมเดลเรียนรู้มา ไม่ใช่หลักฐานทางชีวภาพหรือความเชื่อมโยงทางเภสัชวิทยาจริง ผลทำนายอันดับต้นๆ ส่วนใหญ่ (เช่น conjunctivitis, pseudomembranous conjunctivitis, parasitic conjunctivitis) เป็นโรคตากลุ่มเดียวกันและมีข้อจำกัดเดียวกัน

ข้อบ่งใช้อื่นในรายการทำนายที่มีวรรณกรรมบ้าง (amebic dysentery, gastroduodenitis) ชี้ไปทาง **สัญญาณอันตราย** ไม่ใช่ประโยชน์ในการรักษา

## หลักฐานจากการทดลองทางคลินิก

ปัจจุบันยังไม่มีการลงทะเบียนการทดลองทางคลินิกที่เกี่ยวข้อง

## หลักฐานจากวรรณกรรม

ปัจจุบันยังไม่มีวรรณกรรมที่เกี่ยวข้องกับเยื่อบุตาอักเสบติดต่อเฉียบพลัน

<!-- review:begin th-lic-20261031-loperamide-1 -->

> **แก้ไขจากการตรวจสอบ (2026-10-31)**: ข้อความเดิมคือ “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย.” ลบออก: ข้อความไม่ตรงกับข้อมูลทะเบียนตำรับยาในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-10-31) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261031-loperamide-1 -->

## ข้อมูลการวางจำหน่ายในประเทศไทย

<!-- licenses:begin -->

| เลขทะเบียน | ผลิตภัณฑ์ | รูปแบบยา | สถานะ |
|------|------|------|------|
| 1A 102/57 | ENTERMID | COMPRESSED TABLET | คงอยู่ |
| 1A 1526/30 | LOMIDE (2 MG CAPSULE) | CAPSULE, HARD | คงอยู่ |
| 1A 1715/28 | MODIM CAPSULES | CAPSULE, HARD | คงอยู่ |
| 1A 176/55 | MECODIUM | COMPRESSED TABLET | คงอยู่ |
| 1A 1798/30 | LONOX | TABLET | คงอยู่ |
| 1A 187/39 | DAINOX | CAPSULE, HARD | คงอยู่ |
| 1A 1977/28 | NOXZY | TABLET | คงอยู่ |
| 1A 203/62 | SBOB(CAPSULE) | CAPSULE, HARD | คงอยู่ |
| 1A 2147/29 | DICOTIL | COMPRESSED TABLET | คงอยู่ |
| 1A 226/33 | DIARA | TABLET | คงอยู่ |
| 1A 257/58 | LIMATRIL | COMPRESSED TABLET | คงอยู่ |
| 1A 2583/28 | TEDIUM CAPSULES | CAPSULE, HARD | คงอยู่ |
| 1A 27/40 | SBOB | COMPRESSED TABLET | คงอยู่ |
| 1A 33/38 | LOMEDIL | TABLET | คงอยู่ |
| 1A 373/38 | MANTIL TABLET | TABLET | คงอยู่ |
| 1A 377/58 | BISMATRIL | COMPRESSED TABLET | คงอยู่ |
| 1A 38/32 | DIARINE | TABLET | คงอยู่ |
| 1A 4/48 | IMONOX | CAPSULE HARD | คงอยู่ |
| 1A 409/58 | BISMADIUM CAPSULES | HARD CAPSULE | คงอยู่ |
| 1A 416/50 | HIMLOMIDE | CAPSULE HARD | คงอยู่ |
| 1A 447/55 | MECODIUM | CAPSULE HARD | คงอยู่ |
| 1A 457/33 | MANODIUM CAPSULES | CAPSULE, HARD | คงอยู่ |
| 1A 464/49 | LEOMIDE | COMPRESSED TABLET | คงอยู่ |
| 1A 625/31 | IMPELIUM | CAPSULE, HARD | คงอยู่ |
| 1A 67/57 | PATARDIUM CAPSULES | CAPSULE HARD | คงอยู่ |
| 1A 687/34 | DAIVEN | TABLET | คงอยู่ |
| 1A 69/57 | PATARDIUM TABLETS | COMPRESSED TABLET | คงอยู่ |
| 1A 871/30 | SETONOX | TABLET | คงอยู่ |
| 1A 913/30 | MONOX | CAPSULE HARD | คงอยู่ |
| 1A 944/31 | LODIL | TABLET | คงอยู่ |

ตารางนี้แสดงไม่เกิน 30 รายการ (ทะเบียนที่ยังมีผลก่อน) รายการทั้งหมดดูได้ที่ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) ข้อมูลที่ใช้ในรายงานนี้มีทะเบียนตำรับยาทั้งหมด 216 รายการ

<!-- licenses:end -->

## ข้อพิจารณาด้านความปลอดภัย

- **โรคหรือภาวะที่อาจเป็นข้อห้ามใช้ (จากกราฟความรู้ ไม่ใช่ข้อความในเอกสารกำกับยา)**: โรคตับ, โรคถุงน้ำดี, ลำไส้อัมพาต (paralytic ileus), ลำไส้อุดตัน, familial visceral myopathy, โรคบิด, โรคท้องเสียติดเชื้อ และโรคติดเชื้อในลำไส้
- **ปฏิกิริยาระหว่างยา**: พบรายการจากการสืบค้น 100 รายการ ตัวอย่างระดับ **รุนแรง (Major)** ได้แก่ Abiraterone, Ranitidine, Fosamprenavir, Gemfibrozil ส่วนระดับปานกลาง (Moderate) เช่น Codeine, Tramadol, Dihydrocodeine, Chlorpheniramine, Cetirizine, Salbutamol และเอทานอล
- **สัญญาณความปลอดภัยจากวรรณกรรมในข้อบ่งใช้อื่น**: มีรายงานผู้ป่วยภาวะ amoebic colitis รุนแรงหลังใช้ loperamide (อาจเกิด toxic megacolon) และรายงานการกดการหายใจในผู้ป่วยที่มีการอักเสบรุนแรงของทางเดินอาหาร

คำเตือนและข้อห้ามใช้จากเอกสารกำกับยาของ อย. ไทยยังไม่ได้รับการรวบรวม กรุณาดูข้อมูลความปลอดภัยในเอกสารกำกับยา

## สรุปและขั้นตอนถัดไป

**การตัดสินใจ: Hold**

**เหตุผล:**
- ข้อบ่งใช้ที่ทำนายมีเพียงคะแนนจากโมเดล ไม่มีการทดลองทางคลินิก ไม่มีวรรณกรรม และไม่พบกลไกที่สมเหตุสมผล และข้อบ่งใช้อื่นที่มีวรรณกรรมชี้ไปทางความเสี่ยงมากกว่าประโยชน์

<!-- review:begin th-lic-20261106-loperamide-2 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “นอกจากนี้ใบอนุญาตในไทยถูกยกเลิกแล้ว และข้อบ่งใช้อื่นที่มีวรรณกรรมชี้ไปทางความเสี่ยงมากกว่าประโยชน์” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-loperamide-2 -->

**หากต้องการดำเนินการต่อต้อง:**
- ข้อมูลกลไกการออกฤทธิ์ (MOA) จาก DrugBank
- เอกสารกำกับยาของ อย. ไทยเพื่อตรวจสอบคำเตือนและข้อห้ามใช้
- หลักฐานก่อนคลินิกหรือกลไกที่เชื่อมยากับการอักเสบของเยื่อบุตา
- การประเมินความเป็นไปได้ของรูปแบบยาและช่องทางให้ยา (ปัจจุบันมีเฉพาะยารับประทานชนิดเม็ด ซึ่งอาจไม่เหมาะกับโรคตา)
- ทบทวนว่าควรพิจารณาข้อบ่งใช้ทำนายอื่นหรือไม่ แต่ข้อบ่งใช้ที่มีวรรณกรรมในขณะนี้ (amebic dysentery, gastroduodenitis) ชี้ไปที่ความเสี่ยง

<!-- review:begin log -->

## บันทึกการตรวจสอบ

ด้านล่างคือบันทึกการตรวจสอบของหน้านี้ ซึ่งตรวจสอบกับข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) การแก้ไขจำกัดเฉพาะข้อเท็จจริงพื้นฐาน ไม่ได้เขียนการคาดการณ์ของโมเดล ระดับหลักฐาน หรือข้อสรุปใหม่ ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกจากเอกสารกำกับยาทางการหรือฐานข้อมูลที่อ้างถึง (พร้อมคำแปลอย่างไม่เป็นทางการ)

| วันที่ตรวจสอบ | รายการ | การดำเนินการ | แหล่งที่มา |
|------|------|------|------|
| 2026-10-31 | ลบออก: “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “นอกจากนี้ใบอนุญาตในไทยถูกยกเลิกแล้ว” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-19 | ข้อความ “ไม่มีข้อมูลกลไกการออกฤทธิ์” ถูกแทนที่ด้วยข้อความจากเอกสารกำกับยาของสหรัฐฯ | ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกพร้อมแหล่งที่มา | [DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b) |

<!-- review:end log -->

## ข้อจำกัดความรับผิดชอบ

เนื้อหานี้จัดทำขึ้นเพื่อการวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์
จำเป็นต้องมีการตรวจสอบทางคลินิกก่อนนำไปใช้ทางคลินิก

---

