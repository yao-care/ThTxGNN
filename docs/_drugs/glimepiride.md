---
layout: default
title: Glimepiride
parent: เฉพาะการคาดการณ์ (L5)
nav_order: 79
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Glimepiride: ข้อบ่งใช้ใหม่ที่คาดการณ์ กลุ่มอาการ Stiff Person แบบคลาสสิก (Classic Stiff Person Syndrome) (ระดับหลักฐาน L5) ข้อบ่งใช้เดิม: เบาหวานชนิดที่ 2"
monitor_inn: "Glimepiride"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
---

# Glimepiride
{: .fs-9 }

ระดับหลักฐาน: **L5** | ข้อบ่งใช้ที่คาดการณ์: **9** รายการ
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

## Glimepiride: จากเบาหวานชนิดที่ 2 สู่กลุ่มอาการ Stiff Person แบบคลาสสิก
{: .text-alpha }

## สรุปสั้นๆ

Glimepiride เป็นยาในกลุ่มซัลโฟนิลยูเรีย เดิมใช้รักษา **เบาหวานชนิดที่ 2** โมเดล TxGNN คาดการณ์ว่าอาจมีผลต่อ **กลุ่มอาการ Stiff Person แบบคลาสสิก (Classic Stiff Person Syndrome)** แต่ปัจจุบัน **ยังไม่มีการทดลองทางคลินิกหรือวรรณกรรมที่สนับสนุน** ถือเป็นเพียงการทำนายจากโมเดลเท่านั้น

---

## ภาพรวมฉบับย่อ

| รายการ | เนื้อหา |
|------|------|
| ข้อบ่งใช้เดิม | เบาหวานชนิดที่ 2 |
| ข้อบ่งใช้ใหม่ที่ทำนาย | กลุ่มอาการ Stiff Person แบบคลาสสิก (Classic Stiff Person Syndrome) |
| คะแนนการทำนาย TxGNN | 0.9975 |
| ระดับหลักฐาน | L5 |
| สถานะการวางจำหน่ายในไทย | วางจำหน่าย (ทะเบียนที่ยังมีผล 18 จาก 60 รายการ) |
| จำนวนทะเบียนตำรับยา | 60 รายการ (ยังมีผล 18) |
| คำแนะนำในการตัดสินใจ | Hold |

---

## ทำไมการคาดการณ์นี้จึงสมเหตุสมผล?

ตามหัวข้อ “Mechanism of Action” ในเอกสารกำกับยาที่ได้รับอนุมัติจาก FDA สหรัฐอเมริกา (Prescribing Information) ของ Glimepiride (คำแปลอย่างไม่เป็นทางการ): “กลิเมพิไรด์ลดระดับน้ำตาลในเลือดโดยหลักด้วยการกระตุ้นการหลั่งอินซูลินจากเบตาเซลล์ของตับอ่อน ยากลุ่มซัลโฟนิลยูเรียจับกับตัวรับซัลโฟนิลยูเรียที่เยื่อหุ้มเซลล์ของเบตาเซลล์ในตับอ่อน ส่งผลให้ช่องโพแทสเซียมที่ไวต่อ ATP ปิดลง จึงกระตุ้นการหลั่งอินซูลิน” ต้นฉบับภาษาอังกฤษ: "Glimepiride primarily lowers blood glucose by stimulating the release of insulin from pancreatic beta cells. Sulfonylureas bind to the sulfonylurea receptor in the pancreatic beta-cell plasma membrane, leading to closure of the ATP-sensitive potassium channel, thereby stimulating the release of insulin." ([DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa) ฉบับวันที่ 2024-08-20 เข้าถึงเมื่อ 2026-11-19) ตามความรู้ทั่วไป Glimepiride เป็นซัลโฟนิลยูเรียที่ปิดช่อง KATP ของเซลล์เบตาในตับอ่อน เพื่อกระตุ้นการหลั่งอินซูลิน

Stiff Person Syndrome เป็นโรคภูมิต้านตนเองที่เกี่ยวกับระบบ GABA (มักพบแอนติบอดีต่อ GAD65) และพบเบาหวานชนิดที่ 1 ร่วมด้วยบ่อย ความเชื่อมโยงนี้เป็นเพียงโรคร่วม ไม่ใช่กลไกที่ยาจะออกฤทธิ์รักษาโรคโดยตรง

จึงยังไม่มีเหตุผลเชิงกลไกที่ชัดเจนว่า glimepiride จะได้ผลกับโรคนี้ คะแนนสูงมาจากโมเดล TxGNN (deep learning) และอาจสะท้อนความคล้ายคลึงที่โมเดลเรียนรู้ระหว่างโรคที่เกี่ยวข้อง ไม่ใช่หลักฐานทางชีวภาพ

อนึ่ง โมเดลยังทำนายโรคใกล้เคียงอีกหลายโรค ได้แก่ focal stiff limb syndrome, opsismodysplasia, thiamine-responsive dysfunction syndrome, กลุ่มโรคไขมันฝ่อเฉพาะที่ (lipodystrophy) และ pancreatic agenesis ซึ่งทั้งหมดยังไม่มีหลักฐานสนับสนุนเช่นกัน โดย pancreatic agenesis ขัดกับกลไกของยา เพราะยาต้องอาศัยเซลล์เบตาที่ทำงานได้

---

## หลักฐานจากการทดลองทางคลินิก

ปัจจุบันยังไม่มีการลงทะเบียนการทดลองทางคลินิกที่เกี่ยวข้อง

---

## หลักฐานจากวรรณกรรม

ปัจจุบันยังไม่มีวรรณกรรมที่เกี่ยวข้องกับข้อบ่งใช้ที่ทำนายอันดับ 1

<!-- review:begin th-lic-20261031-glimepiride-1 -->

> **แก้ไขจากการตรวจสอบ (2026-10-31)**: ข้อความเดิมคือ “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย.” ลบออก: ข้อความไม่ตรงกับข้อมูลทะเบียนตำรับยาในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-10-31) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261031-glimepiride-1 -->

---

<!-- review:begin th-lt-20261225-glimepiride-1 -->

## การทดลองทางคลินิกที่ขึ้นทะเบียนในประเทศไทย

ตารางนี้แสดงการทดลองทางคลินิกแบบมีการแทรกแซง (interventional) ที่ขึ้นทะเบียนใน ClinicalTrials.gov ซึ่งระบุ Glimepiride เป็นสิ่งที่ศึกษา และมีสถานที่วิจัยอย่างน้อยหนึ่งแห่งในประเทศไทย ตารางนี้ต่างจากหัวข้อ “หลักฐานจากการทดลองทางคลินิก” ในหน้านี้ ซึ่งกล่าวถึงการทดลองของข้อบ่งใช้ที่โมเดลคาดการณ์ โดยไม่จำกัดประเทศ ส่วนตารางนี้ตอบคำถามว่ายานี้มีการทดลองที่ขึ้นทะเบียนในประเทศไทยหรือไม่ ชื่อการทดลองและชื่อสถานที่วิจัยคัดลอกจากข้อมูลที่ขึ้นทะเบียนไว้ ไม่ได้แปล การขึ้นทะเบียนการทดลองไม่ใช่หลักฐานว่ายาได้ผลกับข้อบ่งใช้นั้น และไม่เปลี่ยนระดับหลักฐานหรือข้อเสนอแนะในหน้านี้

| หมายเลขทะเบียน | ชื่อการทดลอง | ระยะ | สถานะ | จำนวนผู้เข้าร่วม | สถานที่วิจัยในประเทศไทย | ช่วงเวลา |
|------|------|------|------|------|------|------|
| [NCT00949442](https://clinicaltrials.gov/study/NCT00949442) | Lantus Versus NPH: Comparison in Insulin Naive People Not Adequately Controlled With at Least One Oral Anti Diabetics (OAD) Treatment | Phase 4 | Completed | 708 | Investigational Site Number 764004 · Investigational Site Number 764001 · Investigational Site Number 764002 และอีก 3 แห่ง | 2009-07 – 2012-07 |
| [NCT01167881](https://clinicaltrials.gov/study/NCT01167881) | Efficacy and Safety of Empagliflozin (BI 10773) With Metformin in Patients With Type 2 Diabetes | Phase 3 | Completed | 1549 | 1245.28.66006 Boehringer Ingelheim Investigational Site · 1245.28.66007 Boehringer Ingelheim Investigational Site · 1245.28.66004 Boehringer Ingelheim Investigational Site และอีก 1 แห่ง | 2010-08 – 2015-08 |
| [NCT00318422](https://clinicaltrials.gov/study/NCT00318422) | Effect of Liraglutide on Blood Glucose Control in Subjects With Type 2 Diabetes | Phase 3 | Completed | 1041 | Novo Nordisk Investigational Site | 2006-05 – 2007-05 |
| [NCT00680745](https://clinicaltrials.gov/study/NCT00680745) | Efficacy and Safety of Dapagliflozin in Combination With Glimepiride (a Sulphonylurea) in Type 2 Diabetes Patients | Phase 3 | Completed | 597 | Research Site | 2008-04 – 2010-05 |
| [NCT01494987](https://clinicaltrials.gov/study/NCT01494987) | Ranolazine When Added to Glimepiride in Subjects With Type 2 Diabetes Mellitus | Phase 3 | Completed | 431 | Chulalongkorn University · Phramongkutklao Hospital · Rajavithi Hospital และอีก 1 แห่ง | 2012-01 – 2013-08 |
| [NCT01495013](https://clinicaltrials.gov/study/NCT01495013) | A Comparison of Atorvastatin and Glimepiride Fixed Dose Combination and Atorvastatin and Glimepiride Loose Combination in the Treatment of Patients Wi… | Phase 3 | Completed | 427 | GSK Investigational Site | 2011-12 – 2013-09 |

แหล่งที่มา: ClinicalTrials.gov (ตัวกรอง AREA[LocationCountry]Thailand AND AREA[StudyType]INTERVENTIONAL) พบ 6 รายการ แสดงในตาราง 6 รายการ เรียงตามระยะการทดลองและจำนวนผู้เข้าร่วม ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lt-20261225-glimepiride-1 -->

## ข้อมูลการวางจำหน่ายในประเทศไทย

<!-- licenses:begin -->

| เลขทะเบียน | ผลิตภัณฑ์ | รูปแบบยา | สถานะ |
|------|------|------|------|
| 1A 10/53 (NG) | DIAGLIP 3 MG TABLET | COMPRESSED TABLET | คงอยู่ |
| 1A 11/59 (NG) | LOSU-4 | COMPRESSED TABLET | คงอยู่ |
| 1A 21/58 (NG) | GLIPARIL 3 | COMPRESSED TABLET | คงอยู่ |
| 1A 27/55 (NG) | GLIPARIL 2 | compressed tablet | คงอยู่ |
| 1A 29/55 (NG) | AMARAX 2 | compressed tablet | คงอยู่ |
| 1A 29/57 (NG) | LOSU-2 | COMPRESSED TABLET | คงอยู่ |
| 1A 34/56 (NG) | GLAZER | COMPRESSED TABLET | คงอยู่ |
| 1A 4/56 (NG) | LOSU-3 | COMPRESSED TABLET | คงอยู่ |
| 1A 46/56 (NG) | DIAGLIP 4 MG TABLET | COMPRESSED TABLET | คงอยู่ |
| 1A 8/53 (NG) | DIAGLIP 2 MG TABLET | COMPRESSED TABLET | คงอยู่ |
| 1C 39/50 (N) | AMARYL (4 MG) | TABLET | คงอยู่ |
| 1C 39/50 (NC) | AMARYL (4 MG) | COMPRESSED TABLET | ปลด SMP(27 ธันวาคม 2555) |
| 1C 40/50 (N) | AMARYL (3 MG) | TABLET | คงอยู่ |
| 1C 41/50 (N) | AMARYL (2 MG) | TABLET | คงอยู่ |
| 1C 77/52 (NC) | AMARYL (4 MG) | COMPRESSED TABLET | ปลด SMP(27 ธันวาคม 2555) |
| 1C 9/57 (NG) | GLIMEPIRIDE SANDOZ(R) (2 MG) | COMPRESSED TABLET | คงอยู่ |
| 2C 37/53 (NC) | AMARYL M SR (TABLET 2/500 MG) | SUSTAINED RELEASE TABLET | ปลด SMP(31 มีนาคม 2557) |
| 2C 9/51 (NC) | AMARYL M (TABLET 2/500 MG) | FILM - COATED TABLET | ปลด SMP(27 ธันวาคม 2555) |
| 1A 103/63 (NG) | GLIMEPIRIDE 3 | TABLET | ยกเลิก |
| 1A 22/58 (NG) | GLIMEPIRIDE 3 | COMPRESSED TABLET | ยกเลิก(7 ธันวาคม 2563) |
| 1A 28/55 (NG) | GLIMEPIRIDE 2 | compressed tablet | ยกเลิก(8 กรกฎาคม 2559) |
| 1A 28/57 (NG) | LOSU-1 | COMPRESSED TABLET | ยกเลิก(17 เมษายน 2562) |
| 1A 9/53 (NG) | DIAGLIP 1 MG TABLET | COMPRESSED TABLET | ยกเลิก |
| 1B 2/58 (NG) | NIKP-GLIMEPIRIDE TABLET 3 MG | COMPRESSED TABLET | ยกเลิก(11 มิถุนายน 2562) |
| 1C 10/57 (NG) | GLIMEPIRIDE SANDOZ(R) (3 MG) | COMPRESSED TABLET | ยกเลิก(18 ธันวาคม 2563) |
| 1C 11/57 (NG) | GLYPRIDE 2 | compressed tablet | ยกเลิก(30 มีนาคม 2559) |
| 1C 11/59 (NG) | NIKP-GLIMEPIRIDE TABLET 3 MG | COMPRESSED TABLET | ยกเลิก |
| 1C 157/41 (N) | AMARYL (1 MG) | COMPRESSED TABLET | ยกเลิก(8 พฤศจิกายน 2562) |
| 1C 157/41 (NC) | AMARYL 1.0 | COMPRESSED TABLET | ยกเลิก(20 สิงหาคม 2542) |
| 1C 158/41 (N) | AMARYL (2 MG) | COMPRESSED TABLET | ยกเลิก(8 พฤศจิกายน 2562) |

ตารางนี้แสดงไม่เกิน 30 รายการ (ทะเบียนที่ยังมีผลก่อน) รายการทั้งหมดดูได้ที่ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) ข้อมูลที่ใช้ในรายงานนี้มีทะเบียนตำรับยาทั้งหมด 60 รายการ

<!-- licenses:end -->

---

<!-- review:begin th-lf-20261225-glimepiride-1 -->

## สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย

ตารางนี้สร้างโดยโปรแกรมจากข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) ที่ใช้ในรายงานนี้ ข้อมูลของ Glimepiride มีทะเบียนตำรับยา 60 รายการ ยังมีผล 18 รายการ และยกเลิกแล้ว 42 รายการ ตัวเลขในตารางนับเฉพาะทะเบียนที่ยังมีผล ข้อความในคอลัมน์รายการคัดลอกจากต้นฉบับของ อย. ไม่ได้แปล

| หมวด | รายการ (ตามต้นฉบับของ อย.) | จำนวนทะเบียนที่ยังมีผล |
|------|------|------|
| รูปแบบยา | COMPRESSED TABLET | 11 |
| รูปแบบยา | TABLET | 3 |
| รูปแบบยา | compressed tablet | 2 |
| รูปแบบยา | SUSTAINED RELEASE TABLET | 1 |
| รูปแบบยา | FILM - COATED TABLET | 1 |
| ประเภทยาตามกฎหมาย | ยาอันตราย | 17 |
| ประเภทยาตามกฎหมาย | ยาควบคุมพิเศษ | 1 |
| ประเภทสูตร | ยาเดี่ยว | 16 |
| ประเภทสูตร | สูตรผสม | 2 |
| ผู้รับอนุญาต | บริษัท ซาโนฟี่-อเวนตีส (ประเทศไทย) จำกัด | 7 |
| ผู้รับอนุญาต | บริษัท โปลิฟาร์ม จำกัด | 4 |
| ผู้รับอนุญาต | บริษัท สยามเภสัช จำกัด | 3 |
| ผู้รับอนุญาต | บริษัท ยูนีซัน จำกัด | 3 |
| ผู้รับอนุญาต | บริษัทแซนดอส (ประเทศไทย) จำกัด | 1 |

แหล่งที่มา: ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (pertento) ตามข้อมูลที่ใช้ในรายงานนี้ นับจากทะเบียนที่ยังมีผล 18 รายการ โปรแกรมคำนวณใหม่ทุกครั้งที่ข้อมูลทะเบียนเปลี่ยน ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lf-20261225-glimepiride-1 -->

## ข้อพิจารณาด้านความปลอดภัย

ข้อมูลคำเตือนและข้อห้ามใช้จากเอกสารกำกับยายังไม่ครบถ้วน กรุณาดูข้อมูลความปลอดภัยในเอกสารกำกับยา

**โรคที่ฐานความรู้ระบุว่ามีความเกี่ยวข้องกับข้อห้ามใช้** (ไม่ได้มาจากเอกสารกำกับยา ควรตรวจสอบเพิ่มเติม):
- โรคไต โรคตับ โรคถุงน้ำดี
- ภาวะหัวใจล้มเหลวเรื้อรัง
- ภาวะพร่องฮอร์โมนต่อมใต้สมอง (เช่น hypopituitarism, Sheehan syndrome, การขาดโกรทฮอร์โมน)
- ภาวะฮอร์โมนเพศต่ำจากต่อมใต้สมอง (เช่น Kallmann syndrome)
- โรคกระดูกพรุน (รวมถึงหลังหมดประจำเดือน)
- โรคต่อมไทมัส
- โรคติดเชื้อ

**ปฏิกิริยาระหว่างยา** (พบทั้งหมด 100 รายการ แสดงรายการหลัก):
- ระดับปานกลาง: phenylephrine, pseudoephedrine, epinephrine, salbutamol, formoterol, acebutolol, acetazolamide, famotidine, ranitidine, acitretin, ketorolac, ibuprofen, ethinylestradiol, hydrocortisone, albiglutide, ethanol, nitazoxanide, hydrochlorothiazide
- ระดับเล็กน้อย: hydrocortisone (ทาภายนอก), alclometasone (ทาภายนอก)

---

## สรุปและขั้นตอนถัดไป

**การตัดสินใจ: Hold**

**เหตุผล:**
- มีเพียงคะแนนทำนายจากโมเดล ไม่มีการทดลองทางคลินิกหรือวรรณกรรมสนับสนุน และไม่มีเหตุผลเชิงกลไกที่ชัดเจน
- ข้อมูลความปลอดภัยจากเอกสารกำกับยายังขาด

<!-- review:begin th-lic-20261106-glimepiride-2 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “ทะเบียนยาในไทยถูกยกเลิกทั้งหมด และข้อมูลความปลอดภัยจากเอกสารกำกับยายังขาด” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-glimepiride-2 -->

**หากต้องการดำเนินการต่อต้อง:**
- ข้อมูลกลไกการออกฤทธิ์ของยา (เช่น จาก DrugBank)
- ข้อมูลคำเตือนและข้อห้ามใช้จากเอกสารกำกับยาของ อย. ไทย
- การทบทวนวรรณกรรมและการศึกษาก่อนคลินิกว่ายามีผลต่อกลไก GABA หรือภูมิต้านตนเองใน Stiff Person Syndrome หรือไม่
- ตรวจสอบสถานะทะเบียนและแนวทางการขึ้นทะเบียนใหม่ หากต้องการนำยามาใช้ในประเทศ
- ประเมินความเสี่ยงภาวะน้ำตาลในเลือดต่ำในผู้ป่วยที่ไม่ได้เป็นเบาหวาน

<!-- review:begin log -->

## บันทึกการตรวจสอบ

ด้านล่างคือบันทึกการตรวจสอบของหน้านี้ ซึ่งตรวจสอบกับข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) การแก้ไขจำกัดเฉพาะข้อเท็จจริงพื้นฐาน ไม่ได้เขียนการคาดการณ์ของโมเดล ระดับหลักฐาน หรือข้อสรุปใหม่ ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกจากเอกสารกำกับยาทางการหรือฐานข้อมูลที่อ้างถึง (พร้อมคำแปลอย่างไม่เป็นทางการ)

| วันที่ตรวจสอบ | รายการ | การดำเนินการ | แหล่งที่มา |
|------|------|------|------|
| 2026-10-31 | ลบออก: “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “ทะเบียนยาในไทยถูกยกเลิกทั้งหมด และ” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-19 | ข้อความ “ไม่มีข้อมูลกลไกการออกฤทธิ์” ถูกแทนที่ด้วยข้อความจากเอกสารกำกับยาของสหรัฐฯ | ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกพร้อมแหล่งที่มา | [DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa) |
| 2026-12-25 | การทดลองที่ขึ้นทะเบียนในประเทศไทย 6 รายการ (คัดจาก ClinicalTrials.gov ตามประเทศของสถานที่วิจัย) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ClinicalTrials.gov](https://clinicaltrials.gov/) |
| 2026-12-25 | สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย (นับจากทะเบียนที่ยังมีผล 18 รายการ) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) |

<!-- review:end log -->

## ข้อจำกัดความรับผิดชอบ

เนื้อหานี้จัดทำขึ้นเพื่อการวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์
จำเป็นต้องมีการตรวจสอบทางคลินิกก่อนนำไปใช้ทางคลินิก

---

