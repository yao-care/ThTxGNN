---
layout: default
title: Propofol
parent: หลักฐานระดับสูง (L1-L2)
nav_order: 131
evidence_level: L2
indication_count: 5
last_modified_at: 2026-12-22
description: "Propofol: ข้อบ่งใช้ใหม่ที่คาดการณ์ ไมเกรน (Migraine Disorder) (ระดับหลักฐาน L2) ข้อบ่งใช้เดิม: ยาสลบ"
monitor_inn: "Propofol"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "Prinzmetal angina", "nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
---

# Propofol
{: .fs-9 }

ระดับหลักฐาน: **L2** | ข้อบ่งใช้ที่คาดการณ์: **5** รายการ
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

## Propofol: จากยาสลบสู่ไมเกรน
{: .text-alpha }

## สรุปสั้นๆ

Propofol เป็นยาสลบชนิดฉีดที่ขึ้นทะเบียนในไทยสำหรับใช้เป็นยาสลบ โมเดล TxGNN คาดการณ์ว่ายานี้อาจมีผลต่อ **ไมเกรน (Migraine Disorder)** โดยเฉพาะการระงับอาการไมเกรนเฉียบพลันที่รักษายาก ปัจจุบันมี **การทดลองทางคลินิก 3 รายการ** และ **วรรณกรรม 20 ฉบับ** สนับสนุนแนวทางนี้ รวมถึงการทดลองแบบสุ่มหลายรายการ

---

## ภาพรวมฉบับย่อ

| รายการ | เนื้อหา |
|------|------|
| ข้อบ่งใช้เดิม | ยาสลบ |
| ข้อบ่งใช้ใหม่ที่ทำนาย | ไมเกรน (Migraine Disorder) |
| คะแนนการทำนาย TxGNN | 0.9969 |
| ระดับหลักฐาน | L2 |
| สถานะการวางจำหน่ายในไทย | วางจำหน่าย (ทะเบียนที่ยังมีผล 10 จาก 43 รายการ) |
| จำนวนทะเบียนตำรับยา | 43 รายการ (ยังมีผล 10) |
| คำแนะนำในการตัดสินใจ | Proceed with Guardrails |

---

## ทำไมการคาดการณ์นี้จึงสมเหตุสมผล?

ตามหัวข้อ “Mechanism of Action” ในเอกสารกำกับยาที่ได้รับอนุมัติจาก FDA สหรัฐอเมริกา (Prescribing Information) ของ Propofol (คำแปลอย่างไม่เป็นทางการ): “กลไกการออกฤทธิ์ เช่นเดียวกับยาระงับความรู้สึกทั่วไปทั้งหมด ยังเป็นที่เข้าใจได้น้อย อย่างไรก็ตาม เชื่อว่า propofol ก่อให้เกิดฤทธิ์สงบประสาท/ระงับความรู้สึกโดยการปรับเสริมเชิงบวกต่อการทำงานยับยั้งของสารสื่อประสาท GABA ผ่านตัวรับ GABA A ชนิดที่ควบคุมด้วยลิแกนด์” ต้นฉบับภาษาอังกฤษ: "The mechanism of action, like all general anesthetics, is poorly understood. However, propofol is thought to produce its sedative/anesthetic effects by the positive modulation of the inhibitory function of the neurotransmitter GABA through the ligand-gated GABA A receptors." ([DailyMed: Diprivan (propofol) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e3105799-a4b6-f3f4-e6e2-b2b29bbdb538) ฉบับวันที่ 2025-09-11 เข้าถึงเมื่อ 2026-11-19) แต่ตามความรู้ทางเภสัชวิทยา Propofol ออกฤทธิ์เป็นตัวปรับเพิ่มฤทธิ์ของตัวรับ GABA-A (positive allosteric modulator) ทำให้ระบบประสาทส่วนกลางถูกกด จึงใช้เป็นยาสลบได้

กลไกนี้อาจเชื่อมโยงกับไมเกรนได้ มีรายงานว่า Propofol ช่วยยับยั้ง cortical spreading depression ซึ่งเป็นปรากฏการณ์ทางประสาทที่เชื่อว่าเกี่ยวข้องกับออร่าและอาจกระตุ้นอาการปวดไมเกรน และอาจกดการส่งสัญญาณความเจ็บปวดผ่านระบบไตรเจมินัล-หลอดเลือด ซึ่งอธิบายผลระงับไมเกรนที่รักษายากได้

อย่างไรก็ตาม ต้องใช้ในสถานที่ที่มีการเฝ้าระวังอย่างใกล้ชิด (เช่น ห้องฉุกเฉิน) เพราะมีความเสี่ยงต่อการง่วงซึม การกดการหายใจ และความดันโลหิตต่ำ

<!-- review:begin th-lic-20261031-propofol-1 -->

> **แก้ไขจากการตรวจสอบ (2026-10-31)**: ข้อความเดิมคือ “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย.” ลบออก: ข้อความไม่ตรงกับข้อมูลทะเบียนตำรับยาในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-10-31) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261031-propofol-1 -->

---

## หลักฐานจากการทดลองทางคลินิก

| หมายเลขการทดลอง | ระยะ | สถานะ | จำนวนผู้เข้าร่วม | ผลลัพธ์หลัก |
|---------|------|------|------|---------|
| [NCT01604785](https://clinicaltrials.gov/study/NCT01604785) | Phase 2/3 | เสร็จสิ้น | 74 | Propofol ขนาดต่ำเพื่อระงับไมเกรนในเด็กที่ห้องฉุกเฉิน |
| [NCT02485418](https://clinicaltrials.gov/study/NCT02485418) | ไม่ระบุระยะ | เสร็จสิ้น | 40 | การให้ Propofol ขนาดต่ำทางหลอดเลือดดำเพื่อระงับไมเกรนในเด็ก ประเมินประสิทธิผลและขนาดยาที่ปลอดภัย |
| [NCT02492295](https://clinicaltrials.gov/study/NCT02492295) | ไม่ระบุระยะ | ยุติก่อนกำหนด | 12 | Propofol ขนาดต่ำสำหรับไมเกรนรุนแรงที่ดื้อต่อการรักษาในห้องฉุกเฉิน ยุติเร็วจึงให้หลักฐานน้อย |

---

## หลักฐานจากวรรณกรรม

| PMID | ปี | ประเภท | วารสาร | ผลลัพธ์หลัก |
|------|-----|------|------|---------|
| [33070469](https://pubmed.ncbi.nlm.nih.gov/33070469/) | 2021 | RCT | Emerg Med Australas | เปรียบเทียบ Propofol กับยาหลอกในผู้ใหญ่ที่เป็นไมเกรนเฉียบพลันในห้องฉุกเฉิน |
| [29456086](https://pubmed.ncbi.nlm.nih.gov/29456086/) | 2018 | RCT | J Emerg Med | Propofol ขนาดต่ำในไมเกรนเด็ก (การทดลองแบบสุ่มเชิงติดตามไปข้างหน้า) |
| [32705801](https://pubmed.ncbi.nlm.nih.gov/32705801/) | 2020 | RCT (นำร่อง) | Emerg Med Australas | Propofol ขนาดสำหรับการทำหัตถการเทียบกับการรักษามาตรฐานในห้องฉุกเฉิน |
| [35402989](https://pubmed.ncbi.nlm.nih.gov/35402989/) | 2022 | RCT | Arch Acad Emerg Med | Propofol + Granisetron เทียบกับ Propofol + Metoclopramide ในไมเกรนเฉียบพลัน |
| [35573713](https://pubmed.ncbi.nlm.nih.gov/35573713/) | 2022 | RCT | Arch Acad Emerg Med | Sumatriptan + Propofol เทียบกับ Sumatriptan อย่างเดียว |
| [31621134](https://pubmed.ncbi.nlm.nih.gov/31621134/) | 2020 | การทบทวนอย่างเป็นระบบ | Acad Emerg Med | ทบทวนความปลอดภัยและประสิทธิผลของ Propofol ในไมเกรนเฉียบพลันที่ห้องฉุกเฉิน |
| [26790849](https://pubmed.ncbi.nlm.nih.gov/26790849/) | 2016 | การทบทวนอย่างเป็นระบบ | Headache | ทบทวนการรักษาไมเกรนเฉียบพลันในเด็กที่ห้องฉุกเฉิน |
| [41321235](https://pubmed.ncbi.nlm.nih.gov/41321235/) | 2026 | Review | Headache | ปรับปรุงแนวทางของ American Headache Society เรื่องยาฉีดรักษาไมเกรนเฉียบพลันในห้องฉุกเฉิน |
| [27454834](https://pubmed.ncbi.nlm.nih.gov/27454834/) | 2016 | Case series | Expert Rev Neurother | โปรไฟล์ยา Propofol ในไมเกรนดื้อต่อการรักษา |
| [10759925](https://pubmed.ncbi.nlm.nih.gov/10759925/) | 2000 | รายงานผู้ป่วย | Headache | Propofol ทางหลอดเลือดดำมีประสิทธิผลเฉพาะตัวในไมเกรนที่รักษายาก |

---

<!-- review:begin th-lt-20261225-propofol-1 -->

## การทดลองทางคลินิกที่ขึ้นทะเบียนในประเทศไทย

ตารางนี้แสดงการทดลองทางคลินิกแบบมีการแทรกแซง (interventional) ที่ขึ้นทะเบียนใน ClinicalTrials.gov ซึ่งระบุ Propofol เป็นสิ่งที่ศึกษา และมีสถานที่วิจัยอย่างน้อยหนึ่งแห่งในประเทศไทย ตารางนี้ต่างจากหัวข้อ “หลักฐานจากการทดลองทางคลินิก” ในหน้านี้ ซึ่งกล่าวถึงการทดลองของข้อบ่งใช้ที่โมเดลคาดการณ์ โดยไม่จำกัดประเทศ ส่วนตารางนี้ตอบคำถามว่ายานี้มีการทดลองที่ขึ้นทะเบียนในประเทศไทยหรือไม่ ชื่อการทดลองและชื่อสถานที่วิจัยคัดลอกจากข้อมูลที่ขึ้นทะเบียนไว้ ไม่ได้แปล การขึ้นทะเบียนการทดลองไม่ใช่หลักฐานว่ายาได้ผลกับข้อบ่งใช้นั้น และไม่เปลี่ยนระดับหลักฐานหรือข้อเสนอแนะในหน้านี้

| หมายเลขทะเบียน | ชื่อการทดลอง | ระยะ | สถานะ | จำนวนผู้เข้าร่วม | สถานที่วิจัยในประเทศไทย | ช่วงเวลา |
|------|------|------|------|------|------|------|
| [NCT01540084](https://clinicaltrials.gov/study/NCT01540084) | Cocktail Sedation Containing Propofol Versus Conventional Sedation for Endoscopic Retrograde Cholangiopancreatography (ERCP) | Phase 4 | Completed | 205 | Gastroenterology Unit, King Chulalongkorn Memorial Hospital | 2006-12 – 2009-12 |
| [NCT01709422](https://clinicaltrials.gov/study/NCT01709422) | Efficacy and Safety Profiles of Combination Sedation Propofol With Midazolam and Meperidine. | Phase 4 | Completed | 140 | NKC Institues of Gastroenterology and Hepatology, Prince of Songkla University | 2010-06 – 2012-11 |
| [NCT02733705](https://clinicaltrials.gov/study/NCT02733705) | Intravenous Propofol and Fentanyl vs Propofol for Sedation in TRUS Biopsy | Phase 4 | Completed | 124 | Sirilak Suksompong | 2017-01-01 – 2018-05-31 |
| [NCT02065947](https://clinicaltrials.gov/study/NCT02065947) | Three-level Injection Paravertebral Block vs General Anesthesia in Mastectomy | Phase 1/2 | Completed | 60 | Faculty of Medicine Ramathibodi Hospital | 2013-10 |
| [NCT03120442](https://clinicaltrials.gov/study/NCT03120442) | Postoperative Delirium After Total Knee Arthroplasty Under Regional Anesthesia | N/A | Unknown | 600 | Siriraj Hospital | 2017-06-14 – 2022-08 |
| [NCT06203405](https://clinicaltrials.gov/study/NCT06203405) | The Efficacy of P0.1-guided Sedation Protocol in Critically Ill Patients Receiving Invasive Mechanical Ventilation: A Randomized Controlled Trial | N/A | Recruiting | 214 | Siriraj Hospital | 2023-12-22 – 2026-06-30 |
| [NCT06218680](https://clinicaltrials.gov/study/NCT06218680) | Efficacy of Low Dose Propofol Given at the End of Sevoflurane Anesthesia for Prevention of Emergence Agitation in Pediatric Patient Undergoing MRI Sca… | N/A | Unknown | 134 | Khon kaen University | 2024-01-20 – 2025-04-30 |
| [NCT04051099](https://clinicaltrials.gov/study/NCT04051099) | Bilateral Superficial Cervical Plexus Block in Thyroid/Parathyroid Surgery | N/A | Unknown | 52 | Faculty of Medicine Siriraj Hospital, Mahidol University | 2018-03-01 – 2021-12-15 |
| [NCT04664595](https://clinicaltrials.gov/study/NCT04664595) | Requirements of Propofol With Target Controlled Infusions for Supraglottic Airway Devices | N/A | Completed | 40 | Price of Songkla University · Songklanagarind Hospital | 2012-06 – 2013-12 |
| [NCT02174913](https://clinicaltrials.gov/study/NCT02174913) | Awakening in Spine Surgery: A Comparison Between Clinical Signs and Bispectral Index | N/A | Completed | 34 | Mahidol University, siriraj hospital | 2014-05 – 2016-02 |

แหล่งที่มา: ClinicalTrials.gov (ตัวกรอง AREA[LocationCountry]Thailand AND AREA[StudyType]INTERVENTIONAL) พบ 10 รายการ แสดงในตาราง 10 รายการ เรียงตามระยะการทดลองและจำนวนผู้เข้าร่วม ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lt-20261225-propofol-1 -->

## ข้อมูลการวางจำหน่ายในประเทศไทย

<!-- licenses:begin -->

| เลขทะเบียน | ผลิตภัณฑ์ | รูปแบบยา | สถานะ |
|------|------|------|------|
| 1C 12/68 | PROPOTROY | EMULSION FOR INJECTION/INFUSION | คงอยู่ |
| 1C 131/56 | TROYPOFOL | STERILE EMULSION | คงอยู่ |
| 1C 134/42 | POFOL INJECTION | EMULSION FOR INJECTION | คงอยู่ |
| 1C 239/46 | PROPOFOL - LIPURO 1 % | LARGE VOLUME PARENTERAL | คงอยู่ |
| 1C 31/62 | DIPRIVAN | EMULSION FOR INJECTION | คงอยู่ |
| 1C 32/53 | FRESOFOL 2% MCT/LCT | STERILE EMULSION | คงอยู่ |
| 1C 360/49 | FRESOFOL 1% MCT/LCT | STERILE EMULSION | คงอยู่ |
| 1C 54/68 | QUIFOL | EMULSION FOR INJECTION/INFUSION | คงอยู่ |
| 1C 60/67 | NUPOVEL | EMULSION FOR INJECTION/INFUSION | คงอยู่ |
| 1C 536/69 | PROPOFOL INJECTION 1% W/V | EMULSION FOR INJECTION | คงอยู่ |
| 1C 106/57 | FRESOFOL 1% MCT/LCT | STERILE EMULSION | ยกเลิก(8 พฤษภาคม 2561) |
| 1C 108/35 | DIPRIVAN | EMULSION | ยกเลิก(24 มีนาคม 2543) |
| 1C 11/50 | PROPOFOL INJECTION | STERILE EMULSION | ยกเลิก(7 พฤษภาคม 2561) |
| 1C 11/62 | PROFOL 1% | EMULSION FOR INJECTION | ยกเลิก |
| 1C 13/48 | PROFOL 1% | STERILE EMULSION | ยกเลิก(24 พฤศจิกายน 2549) |
| 1C 14/50 | PROFOL 1% | STERILE EMULSION | ยกเลิก(1 ธันวาคม 2559) |
| 1C 141/46 | ANEPOL | STERILE EMULSION | ยกเลิก |
| 1C 15/31 | DIPRIVAN | STERILE EMULSION | ยกเลิก(24 มีนาคม 2543) |
| 1C 177/52 | PROPOVAN | STERILE EMULSION | ยกเลิก(8 กรกฎาคม 2559) |
| 1C 178/46 | PROPOFOL 10MG/ML | STERILE EMULSION | ยกเลิก(21 ธันวาคม 2549) |
| 1C 186/45 | DIPRIVAN | STERILE EMULSION | ยกเลิก(12 มิถุนายน 2562) |
| 1C 19/44 | FRESOFOL 1% | STERILE EMULSION | ยกเลิก(29 มีนาคม 2554) |
| 1C 202/47 | RECOFOL | STERILE EMULSION | ยกเลิก(13 พฤศจิกายน 2551) |
| 1C 213/49 | PROPOFOL | STERILE EMULSION | ยกเลิก(30 กันยายน 2551) |
| 1C 214/42 | RECOFOL | STERILE EMULSION | ยกเลิก(27 สิงหาคม 2547) |
| 1C 214/59 | PROFOL 1% | STERILE EMULSION | ยกเลิก(15 กุมภาพันธ์ 2562) |
| 1C 226/51 | PROPOFOL INJECTION 1% | STERILE EMULSION | ยกเลิก(9 เมษายน 2556) |
| 1C 227/51 | PROPOFOL | STERILE EMULSION | ยกเลิก(9 เมษายน 2556) |
| 1C 240/42 | DIPRIVAN | STERILE EMULSION | ยกเลิก(3 กุมภาพันธ์ 2546) |
| 1C 254/41 | PROPOFOL | STERILE EMULSION | ยกเลิก(16 กุมภาพันธ์ 2549) |

ตารางนี้แสดงไม่เกิน 30 รายการ (ทะเบียนที่ยังมีผลก่อน) รายการทั้งหมดดูได้ที่ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) ข้อมูลที่ใช้ในรายงานนี้มีทะเบียนตำรับยาทั้งหมด 43 รายการ

<!-- licenses:end -->

---

<!-- review:begin th-lf-20261225-propofol-1 -->

## สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย

ตารางนี้สร้างโดยโปรแกรมจากข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) ที่ใช้ในรายงานนี้ ข้อมูลของ Propofol มีทะเบียนตำรับยา 43 รายการ ยังมีผล 10 รายการ และยกเลิกแล้ว 33 รายการ ตัวเลขในตารางนับเฉพาะทะเบียนที่ยังมีผล ข้อความในคอลัมน์รายการคัดลอกจากต้นฉบับของ อย. ไม่ได้แปล

| หมวด | รายการ (ตามต้นฉบับของ อย.) | จำนวนทะเบียนที่ยังมีผล |
|------|------|------|
| รูปแบบยา | EMULSION FOR INJECTION/INFUSION | 3 |
| รูปแบบยา | STERILE EMULSION | 3 |
| รูปแบบยา | EMULSION FOR INJECTION | 3 |
| รูปแบบยา | LARGE VOLUME PARENTERAL | 1 |
| ประเภทยาตามกฎหมาย | ยาควบคุมพิเศษ | 10 |
| ประเภทสูตร | ยาเดี่ยว | 10 |
| ผู้รับอนุญาต | ห้างหุ้นส่วนจำกัด ภิญโญฟาร์มาซี | 2 |
| ผู้รับอนุญาต | บริษัท เฟรเซนีอุส คาบี (ไทยแลนด์) จำกัด | 2 |
| ผู้รับอนุญาต | บริษัท เมอร์สเมดิก (ไทยแลนด์) จำกัด | 1 |
| ผู้รับอนุญาต | บริษัท ส.เจริญเภสัชเทรดดิ้ง จำกัด | 1 |
| ผู้รับอนุญาต | บริษัท บี.บราวน์ (ประเทศไทย) จำกัด | 1 |
| ผู้รับอนุญาต | อื่น ๆ อีก 3 รายการ | 3 |

แหล่งที่มา: ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (pertento) ตามข้อมูลที่ใช้ในรายงานนี้ นับจากทะเบียนที่ยังมีผล 10 รายการ โปรแกรมคำนวณใหม่ทุกครั้งที่ข้อมูลทะเบียนเปลี่ยน ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lf-20261225-propofol-1 -->

## ข้อพิจารณาด้านความปลอดภัย

- **โรคที่ฐานความรู้ระบุว่าต้องระวัง/เป็นข้อห้าม** (จากกราฟความรู้ ไม่ใช่ข้อความในเอกสารกำกับยา): ลมชัก, ความดันโลหิตต่ำ, ภาวะหายใจล้มเหลว, หลอดเลือดแดงในสมองแข็ง, ความผิดปกติของการเผาผลาญไขมันที่ถ่ายทอดทางพันธุกรรม, ไขมันในเลือดสูงแบบครอบครัว
- **ปฏิกิริยาระหว่างยา**: พบรายการทั้งหมด 100 รายการ ส่วนใหญ่ระดับปานกลาง ตัวอย่างสำคัญ ได้แก่ morphine, opium, ondansetron, granisetron, dolasetron, clarithromycin, levofloxacin, cisapride, famotidine และยาระบายหลายชนิด (เช่น bisacodyl, lactulose, magnesium citrate) ส่วน metronidazole อยู่ระดับเล็กน้อย
- **ข้อควรระวังเชิงกลไก**: การง่วงซึม การกดการหายใจ และความดันโลหิตต่ำ จึงต้องใช้ในที่ที่มีการเฝ้าระวัง

ควรดูคำเตือนและข้อห้ามใช้ฉบับเต็มในเอกสารกำกับยาเพิ่มเติม

---

## สรุปและขั้นตอนถัดไป

**การตัดสินใจ: Proceed with Guardrails**

**เหตุผล:**
- มีการทดลองระยะ 2/3 ที่เสร็จสิ้นแล้ว 1 รายการ ร่วมกับ RCT หลายฉบับและการทบทวนอย่างเป็นระบบที่สนับสนุนการใช้ในไมเกรนเฉียบพลันที่ห้องฉุกเฉิน
- ยังขาดข้อมูลเอกสารกำกับยา จึงต้องมีมาตรการควบคุมความปลอดภัย

<!-- review:begin th-lic-20261106-propofol-2 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “ทะเบียนในไทยถูกยกเลิก และยังขาดข้อมูลเอกสารกำกับยา” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-propofol-2 -->

**หากต้องการดำเนินการต่อต้อง:**
- ตรวจสอบสถานะทะเบียนและยืนยันผลิตภัณฑ์ที่ยังวางจำหน่ายในไทย
- ดาวน์โหลดเอกสารกำกับยาจากเว็บไซต์ อย. เพื่อรวบรวมคำเตือนและข้อห้ามใช้
- ยืนยันข้อมูลกลไกการออกฤทธิ์จาก DrugBank
- กำหนดให้ใช้เฉพาะในสถานพยาบาลที่เฝ้าระวังการหายใจและความดันโลหิตได้
- ทบทวนปฏิกิริยาระหว่างยากับยากลุ่มโอปิออยด์และยาแก้คลื่นไส้ที่มักใช้ร่วมกันในไมเกรน
- ประเมินกลุ่มผู้ป่วยที่มีโรคตามรายการข้อห้ามจากกราฟความรู้ก่อนใช้

<!-- review:begin th-lic-20261106-propofol-3 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “ตรวจสอบสถานะทะเบียนและยืนยันผลิตภัณฑ์ที่ยังวางจำหน่ายในไทย (ขณะนี้ไม่มีทะเบียนที่ยังใช้ได้)” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-propofol-3 -->

<!-- review:begin log -->

## บันทึกการตรวจสอบ

ด้านล่างคือบันทึกการตรวจสอบของหน้านี้ ซึ่งตรวจสอบกับข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) การแก้ไขจำกัดเฉพาะข้อเท็จจริงพื้นฐาน ไม่ได้เขียนการคาดการณ์ของโมเดล ระดับหลักฐาน หรือข้อสรุปใหม่ ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกจากเอกสารกำกับยาทางการหรือฐานข้อมูลที่อ้างถึง (พร้อมคำแปลอย่างไม่เป็นทางการ)

| วันที่ตรวจสอบ | รายการ | การดำเนินการ | แหล่งที่มา |
|------|------|------|------|
| 2026-10-31 | ลบออก: “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “ทะเบียนในไทยถูกยกเลิก และ” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “ขณะนี้ไม่มีทะเบียนที่ยังใช้ได้” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-19 | ข้อความ “ไม่มีข้อมูลกลไกการออกฤทธิ์” ถูกแทนที่ด้วยข้อความจากเอกสารกำกับยาของสหรัฐฯ | ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกพร้อมแหล่งที่มา | [DailyMed: Diprivan (propofol) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e3105799-a4b6-f3f4-e6e2-b2b29bbdb538) |
| 2026-12-25 | การทดลองที่ขึ้นทะเบียนในประเทศไทย 10 รายการ (คัดจาก ClinicalTrials.gov ตามประเทศของสถานที่วิจัย) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ClinicalTrials.gov](https://clinicaltrials.gov/) |
| 2026-12-25 | สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย (นับจากทะเบียนที่ยังมีผล 10 รายการ) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) |

<!-- review:end log -->

## ข้อจำกัดความรับผิดชอบ

เนื้อหานี้จัดทำขึ้นเพื่อการวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์
จำเป็นต้องมีการตรวจสอบทางคลินิกก่อนนำไปใช้ทางคลินิก

---

