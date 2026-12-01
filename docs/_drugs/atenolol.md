---
layout: default
title: Atenolol
parent: เฉพาะการคาดการณ์ (L5)
nav_order: 21
evidence_level: L5
indication_count: 5
monitor_inn: "Atenolol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease"]
last_modified_at: 2026-11-24
description: "Atenolol: ข้อบ่งใช้ใหม่ที่คาดการณ์ โรคไตจากความดันโลหิตสูงรุนแรง (ระดับหลักฐาน L5) ข้อบ่งใช้เดิม: ความดันโลหิตสูง, โรคหัวใจ"
---

# Atenolol
{: .fs-9 }

ระดับหลักฐาน: **L5** | ข้อบ่งใช้ที่คาดการณ์: **5** รายการ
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

## Atenolol: จากความดันโลหิตสูงและโรคหัวใจ สู่โรคไตจากความดันโลหิตสูงรุนแรง
{: .text-alpha }

## สรุปสั้นๆ

Atenolol เป็นยากลุ่มต้านเบต้าที่ขึ้นทะเบียนในประเทศไทยเพื่อรักษาความดันโลหิตสูงและโรคหัวใจ
โมเดล TxGNN คาดการณ์ว่ายานี้อาจมีผลต่อ **โรคไตจากความดันโลหิตสูงรุนแรง (Malignant Hypertensive Renal Disease)**
แต่ในข้อมูลที่รวบรวมสำหรับรายงานนี้ **ยังไม่มีการทดลองทางคลินิกและไม่มีวรรณกรรมที่ศึกษาโรคนี้โดยตรง** จึงเป็นเพียงการทำนายจากโมเดล

## ภาพรวมฉบับย่อ

| รายการ | เนื้อหา |
|------|------|
| ข้อบ่งใช้เดิม | ความดันโลหิตสูง, โรคหัวใจ |
| ข้อบ่งใช้ใหม่ที่ทำนาย | โรคไตจากความดันโลหิตสูงรุนแรง |
| คะแนนการทำนาย TxGNN | 0.9985 |
| ระดับหลักฐาน | L5 |
| สถานะการวางจำหน่ายในไทย | วางจำหน่าย (ทะเบียนที่ยังมีผล 29 จาก 178 รายการ) |
| จำนวนทะเบียนตำรับยา | 178 รายการ (ยังมีผล 29) |
| คำแนะนำในการตัดสินใจ | Hold |

## ทำไมการคาดการณ์นี้จึงสมเหตุสมผล?

ตามหัวข้อ “Clinical Pharmacology” ในเอกสารกำกับยาที่ได้รับอนุมัติจาก FDA สหรัฐอเมริกา (Prescribing Information) ของ Atenolol (คำแปลอย่างไม่เป็นทางการ): “TENORMIN เป็นยาปิดกั้นตัวรับ beta-adrenergic ชนิดจำเพาะต่อ beta 1 (จำเพาะต่อหัวใจ) ที่ไม่มีฤทธิ์ทำให้เยื่อหุ้มเซลล์คงตัว และไม่มีฤทธิ์กระตุ้นซิมพาเทติกในตัวเอง (partial agonist) อย่างไรก็ตาม ความจำเพาะนี้ไม่สมบูรณ์ เมื่อใช้ขนาดยาสูงขึ้น TENORMIN จะยับยั้งตัวรับ beta 2 -adrenoreceptor ด้วย ซึ่งตัวรับนี้อยู่ที่กล้ามเนื้อของหลอดลมและหลอดเลือดเป็นหลัก” ต้นฉบับภาษาอังกฤษ: "TENORMIN is a beta 1 -selective (cardioselective) beta-adrenergic receptor blocking agent without membrane stabilizing or intrinsic sympathomimetic (partial agonist) activities. This preferential effect is not absolute, however, and at higher doses, TENORMIN inhibits beta 2 -adrenoreceptors, chiefly located in the bronchial and vascular musculature." ([DailyMed: Tenormin (atenolol) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e850b1e-28a4-4ff8-8ed7-bb0b29faa28a) ฉบับวันที่ 2025-09-18 เข้าถึงเมื่อ 2026-11-19) ตามข้อมูลที่ทราบ Atenolol เป็นยาต้านตัวรับเบต้า-1 แบบเลือกจำเพาะ ซึ่งมีใบอนุญาตในไทยสำหรับความดันโลหิตสูงและโรคหัวใจ

ในเชิงกลไก การลดความดันโลหิตและการยับยั้งการหลั่งเรนินจากเซลล์จักซ์ตากลอเมอรูลาร์ อาจช่วยจำกัดการบาดเจ็บของไตจากความดันสูงได้ ความดันโลหิตสูงเป็นต้นเหตุร่วมของข้อบ่งใช้เดิมและโรคที่ทำนายนี้ จึงมีความเชื่อมโยงที่พอเข้าใจได้

อย่างไรก็ตาม ข้อมูลที่รวบรวมไม่มีการทดลองหรือวรรณกรรมสนับสนุนโดยตรง คะแนนจากโมเดลจึงยังไม่ได้รับการยืนยัน

## หลักฐานจากการทดลองทางคลินิก

ปัจจุบันยังไม่มีการลงทะเบียนการทดลองทางคลินิกที่เกี่ยวข้อง

## หลักฐานจากวรรณกรรม

ปัจจุบันยังไม่มีวรรณกรรมที่เกี่ยวข้อง

<!-- review:begin th-lic-20261031-atenolol-1 -->

> **แก้ไขจากการตรวจสอบ (2026-10-31)**: ข้อความเดิมคือ “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย.” ลบออก: ข้อความไม่ตรงกับข้อมูลทะเบียนตำรับยาในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-10-31) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261031-atenolol-1 -->

## ข้อมูลการวางจำหน่ายในประเทศไทย

<!-- licenses:begin -->

| เลขทะเบียน | ผลิตภัณฑ์ | รูปแบบยา | สถานะ |
|------|------|------|------|
| 1A 142/66 | TENOL | FILM-COATED TABLET | คงอยู่ |
| 1A 143/66 | TENOL | FILM-COATED TABLET | คงอยู่ |
| 1A 149/51 | ATENOLOL-NIDA | FILM - COATED TABLET | คงอยู่ |
| 1A 210/32 | ATCARD 50 | FILM-COATED TABLET | คงอยู่ |
| 1A 240/38 | ATENOL 50 | FILM-COATED TABLET | คงอยู่ |
| 1A 241/38 | ATENOL 100 | FILM - COATED TABLET | คงอยู่ |
| 1A 252/49 | ATLOL 100 | FILM - COATED TABLET | คงอยู่ |
| 1A 302/48 | EUTENSIN | FILM - COATED TABLET | คงอยู่ |
| 1A 321/69 | ATELOL 50 | FILM-COATED TABLET | คงอยู่ |
| 1A 425/51 | ATEMIN-50 | FILM - COATED TABLET | คงอยู่ |
| 1A 455/52 | DENOLOL-100 | FILM - COATED TABLET | คงอยู่ |
| 1A 491/36 | PRENOLOL 25 | FILM-COATED TABLET | คงอยู่ |
| 1A 495/32 | PRENOLOL 100 | FILM-COATED TABLET | คงอยู่ |
| 1A 496/32 | PRENOLOL 50 | FILM-COATED TABLET | คงอยู่ |
| 1A 50/39 | TETALIN 100 | FILM-COATED TABLET | คงอยู่ |
| 1A 555/34 | TENOLOL TABLET (50 MG) | FILM - COATED TABLET | คงอยู่ |
| 1A 599/41 | PHARMALOL-100 | FILM - COATED TABLET | คงอยู่ |
| 1A 6/53 | TENAMED 50 | FILM - COATED TABLET | คงอยู่ |
| 1A 63/65 | HIMLOL 100 | FILM-COATED TABLET | คงอยู่ |
| 1A 7/53 | TENAMED 100 | FILM - COATED TABLET | คงอยู่ |
| 1A 82/45 | ATEMIN - 100 | FILM - COATED TABLET | คงอยู่ |
| 1A 86/52 | BETADAY-50 | COMPRESSED TABLET | คงอยู่ |
| 1A 905/43 | TETALIN 50 | FILM - COATED TABLET | คงอยู่ |
| 1C 109/59 | VELORIN 100 | FILM - COATED TABLET | คงอยู่ |
| 1C 111/56 | TENROL - 100 | FILM - COATED TABLET | คงอยู่ |
| 1C 190/46 | TENROL - 50 | FILM - COATED TABLET | คงอยู่ |
| 1C 234/49 | ATENOLOL TABLETS B.P. 50 MG | COMPRESSED TABLET | คงอยู่ |
| 1C 68/45 | CATENOL - 50 | COMPRESSED TABLET | คงอยู่ |
| 1C 69/45 | CATENOL - 100 | COMPRESSED TABLET | คงอยู่ |
| 1A 102/52 | SEFMELOC 100 | FILM - COATED TABLET | ยกเลิก(8 มิถุนายน 2560) |

ตารางนี้แสดงไม่เกิน 30 รายการ (ทะเบียนที่ยังมีผลก่อน) รายการทั้งหมดดูได้ที่ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) ข้อมูลที่ใช้ในรายงานนี้มีทะเบียนตำรับยาทั้งหมด 178 รายการ

<!-- licenses:end -->

## ข้อพิจารณาด้านความปลอดภัย

- **ความสัมพันธ์ที่บันทึกไว้ในฐานความรู้ (ไม่ใช่ข้อห้ามใช้จากเอกสารกำกับยา)**: ฐานความรู้ของ TxGNN บันทึกความสัมพันธ์ด้านข้อห้ามกับโรคต่อไปนี้ เช่น หืด (asthma), ภาวะบล็อกของหัวใจห้องบนและห้องล่าง (atrioventricular block), เบาหวานชนิดที่ 1 และ 2 รวมถึงภาวะคีโตนในเลือดจากเบาหวาน, โรคเรย์โนด์, ภาวะแพ้รุนแรง (anaphylaxis), ตับวาย, ตับอ่อนอักเสบ, โรคลูปัส, สะเก็ดเงิน, เกาต์, ภาวะแคลเซียมในเลือดสูง และภาวะไม่มีปัสสาวะ (anuria)
- **ปฏิกิริยาระหว่างยา**: พบรายการที่ตรวจสอบแล้ว 100 รายการ ส่วนใหญ่อยู่ในระดับปานกลาง ตัวอย่างเช่น epinephrine, hydrocortisone, bupropion, morphine, atropine, กลุ่มยาเกลือแคลเซียม และยาคอร์ติโคสเตียรอยด์ (triamcinolone, betamethasone, budesonide) ส่วน aspirin และ aluminum hydroxide อยู่ในระดับเล็กน้อย

ข้อมูลคำเตือนและข้อห้ามใช้จากเอกสารกำกับยาของ อย. ไทยยังไม่ครบ กรุณาดูข้อมูลความปลอดภัยในเอกสารกำกับยา

## สรุปและขั้นตอนถัดไป

**การตัดสินใจ: Hold**

**เหตุผล:**
- โรคที่ทำนายมีเพียงคะแนนจากโมเดล ไม่มีการทดลองทางคลินิกหรือวรรณกรรมที่ศึกษาโรคนี้โดยตรง (ระดับหลักฐาน L5) และข้อมูลความปลอดภัยจากเอกสารกำกับยายังไม่ครบ

**หากต้องการดำเนินการต่อต้อง:**
- ค้นหาและประเมินวรรณกรรมหรือการศึกษาที่ศึกษา atenolol ในโรคไตจากความดันโลหิตสูงรุนแรงโดยตรง
- เติมข้อมูลกลไกการออกฤทธิ์จาก DrugBank
- ดึงและตรวจสอบคำเตือนและข้อห้ามใช้จากเอกสารกำกับยาของ อย. ไทย
- ประเมินความปลอดภัยในผู้ป่วยโรคไต เนื่องจากยานี้ขับออกทางไตเป็นหลัก

<!-- review:begin log -->

## บันทึกการตรวจสอบ

ด้านล่างคือบันทึกการตรวจสอบของหน้านี้ ซึ่งตรวจสอบกับข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) การแก้ไขจำกัดเฉพาะข้อเท็จจริงพื้นฐาน ไม่ได้เขียนการคาดการณ์ของโมเดล ระดับหลักฐาน หรือข้อสรุปใหม่ ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกจากเอกสารกำกับยาทางการหรือฐานข้อมูลที่อ้างถึง (พร้อมคำแปลอย่างไม่เป็นทางการ)

| วันที่ตรวจสอบ | รายการ | การดำเนินการ | แหล่งที่มา |
|------|------|------|------|
| 2026-10-31 | ลบออก: “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-19 | ข้อความ “ไม่มีข้อมูลกลไกการออกฤทธิ์” ถูกแทนที่ด้วยข้อความจากเอกสารกำกับยาของสหรัฐฯ | ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกพร้อมแหล่งที่มา | [DailyMed: Tenormin (atenolol) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e850b1e-28a4-4ff8-8ed7-bb0b29faa28a) |

<!-- review:end log -->

## ข้อจำกัดความรับผิดชอบ

เนื้อหานี้จัดทำขึ้นเพื่อการวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์
จำเป็นต้องมีการตรวจสอบทางคลินิกก่อนนำไปใช้ทางคลินิก

---

