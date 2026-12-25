---
layout: default
title: Warfarin
parent: เฉพาะการคาดการณ์ (L5)
nav_order: 161
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Warfarin: ข้อบ่งใช้ใหม่ที่คาดการณ์ ภาวะพร่องฮีพาริน โคแฟกเตอร์ 2 (Heparin cofactor 2 deficiency) (ระดับหลักฐาน L5) ข้อบ่งใช้เดิม: ป้องกันลิ่มเลือด"
monitor_inn: "Warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
---

# Warfarin
{: .fs-9 }

ระดับหลักฐาน: **L5** | ข้อบ่งใช้ที่คาดการณ์: **7** รายการ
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

## Warfarin: จากการป้องกันลิ่มเลือดสู่ภาวะพร่องฮีพาริน โคแฟกเตอร์ 2 (Heparin cofactor 2 deficiency)
{: .text-alpha }

## สรุปสั้นๆ

Warfarin เป็นยาต้านการแข็งตัวของเลือดชนิดรับประทาน ซึ่งเดิมใช้ป้องกันลิ่มเลือด
โมเดล TxGNN คาดการณ์ว่าอาจมีผลต่อ **ภาวะเลือดแข็งตัวง่าย (Thrombophilia)** เป็นข้อบ่งใช้ใหม่อันดับต้นที่มีหลักฐานสนับสนุนมากที่สุด
ปัจจุบันมี **การทดลองทางคลินิก 1 รายการ** (Phase 3 สถานะไม่ทราบ ไม่มีผลที่ยืนยันแล้ว) และ **วรรณกรรม 19 ฉบับ** ส่วนใหญ่เป็นบทความทบทวนและรายงานผู้ป่วย

> หมายเหตุ: รายงานนี้ใช้ข้อบ่งใช้ที่ทำนายอันดับ 1 ตามลำดับของข้อมูลคือ "ภาวะพร่องฮีพาริน โคแฟกเตอร์ 2" แต่ข้อบ่งใช้ที่มีหลักฐานมากที่สุดคือ Thrombophilia (อันดับ 4) จึงสรุปทั้งสองไว้ในรายงานเพื่อให้เห็นภาพครบถ้วน ตารางภาพรวมใช้ข้อมูลอันดับ 1 ตามกติกา และมีส่วนเปรียบเทียบข้อบ่งใช้อื่นไว้ด้านล่าง

---

## ภาพรวมฉบับย่อ

| รายการ | เนื้อหา |
|------|------|
| ข้อบ่งใช้เดิม | ป้องกันลิ่มเลือด |
| ข้อบ่งใช้ใหม่ที่ทำนาย | ภาวะพร่องฮีพาริน โคแฟกเตอร์ 2 (Heparin cofactor 2 deficiency) |
| คะแนนการทำนาย TxGNN | 0.9987 |
| ระดับหลักฐาน | L5 |
| สถานะการวางจำหน่ายในไทย | วางจำหน่าย (ทะเบียนที่ยังมีผล 9 จาก 65 รายการ) |
| จำนวนทะเบียนตำรับยา | 65 รายการ (ยังมีผล 9) |
| คำแนะนำในการตัดสินใจ | Hold |

## ข้อบ่งใช้ที่ทำนายอื่นๆ โดยสังเขป

| อันดับ | ข้อบ่งใช้ | คะแนน TxGNN | ระดับหลักฐาน | คำแนะนำ |
|------|------|------|------|------|
| 1 | ภาวะพร่องฮีพาริน โคแฟกเตอร์ 2 | 0.9987 | L5 | Research Question |
| 2 | ภาวะแฟกเตอร์ 5 เกินร่วมกับลิ่มเลือดเกิดเอง | 0.9984 | L5 | Hold |
| 3 | ภาวะพร่องแอนติทรอมบิน ชนิดที่ 2 | 0.9984 | L5 | Research Question |
| 4 | ภาวะเลือดแข็งตัวง่าย (Thrombophilia) | 0.9975 | L3 | Proceed with Guardrails |
| 5 | ข้ออักเสบรูมาตอยด์ | 0.9921 | L4 | Hold |
| 6 | โรคถุงน้ำเต้านม (Fibrocystic) | 0.9920 | L5 | Hold |
| 7–9 | โรคเต้านมไม่ร้ายแรงอื่นๆ (3 รายการ) | 98.7–0.9910 | L5 | Hold |

---

## ทำไมการคาดการณ์นี้จึงสมเหตุสมผล?

ตามหัวข้อ “Mechanism of Action” ในเอกสารกำกับยาที่ได้รับอนุมัติจาก FDA สหรัฐอเมริกา (Prescribing Information) ของ Warfarin (คำแปลอย่างไม่เป็นทางการ): “Warfarin ออกฤทธิ์โดยการยับยั้งการสังเคราะห์ปัจจัยการแข็งตัวของเลือดที่ขึ้นกับวิตามินเค ซึ่งได้แก่ Factors II, VII, IX และ X และโปรตีนต้านการแข็งตัวของเลือด C และ S วิตามินเคเป็นโคแฟกเตอร์ที่จำเป็นสำหรับการสังเคราะห์ปัจจัยการแข็งตัวของเลือดที่ขึ้นกับวิตามินเคภายหลังไรโบโซม วิตามินเคส่งเสริมการสังเคราะห์ทางชีวภาพของหมู่ γ-carboxyglutamic acid ในโปรตีนซึ่งจำเป็นต่อฤทธิ์ทางชีวภาพ” ต้นฉบับภาษาอังกฤษ: "Warfarin acts by inhibiting the synthesis of vitamin K-dependent clotting factors, which include Factors II, VII, IX, and X, and the anticoagulant proteins C and S. Vitamin K is an essential cofactor for the post ribosomal synthesis of the vitamin K-dependent clotting factors. Vitamin K promotes the biosynthesis of γ-carboxyglutamic acid residues in the proteins that are essential for biological activity." ([DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) ฉบับวันที่ 2026-10-28 เข้าถึงเมื่อ 2026-11-19) ตามข้อมูลที่ทราบ Warfarin เป็นยากลุ่มต้านวิตามินเค ยับยั้งการสร้างปัจจัยการแข็งตัวของเลือดที่ขึ้นกับวิตามินเค (แฟกเตอร์ II, VII, IX, X) ประสิทธิผลในการป้องกันลิ่มเลือดได้รับการพิสูจน์แล้ว และในเชิงกลไกอาจใช้ได้กับภาวะที่เลือดแข็งตัวง่าย

ในภาวะพร่องฮีพาริน โคแฟกเตอร์ 2 และภาวะพร่องแอนติทรอมบิน ร่างกายสูญเสียการยับยั้งทรอมบินตามธรรมชาติ การลดการสร้างปัจจัยการแข็งตัวของเลือดด้วย Warfarin จึงอาจชดเชยแนวโน้มเกิดลิ่มเลือดได้ อย่างไรก็ตาม หลักฐานปัจจุบันจำกัดอยู่ที่รายงานผู้ป่วย ซึ่งหลายรายงานเพียงระบุว่าผู้ป่วยได้รับ Warfarin ไม่ได้ทดสอบประสิทธิผลโดยตรง

สำหรับ Thrombophilia โดยรวม Warfarin เป็นยาที่ใช้ป้องกันการเกิดลิ่มเลือดซ้ำอยู่แล้วในทางปฏิบัติ ส่วนข้อบ่งใช้เช่นข้ออักเสบรูมาตอยด์และโรคเต้านมไม่ร้ายแรงไม่พบกลไกที่สมเหตุสมผล หลักฐานที่พบเป็นเพียงการศึกษาปฏิกิริยาระหว่างยา

---

## หลักฐานจากการทดลองทางคลินิก

ข้อบ่งใช้อันดับ 1 (ภาวะพร่องฮีพาริน โคแฟกเตอร์ 2) ปัจจุบันยังไม่มีการลงทะเบียนการทดลองทางคลินิกที่เกี่ยวข้อง

สำหรับ Thrombophilia (อันดับ 4) มีการทดลองดังนี้:

| หมายเลขการทดลอง | ระยะ | สถานะ | จำนวนผู้เข้าร่วม | ผลลัพธ์หลัก |
|---------|------|------|------|---------|
| [NCT00895505](https://clinicaltrials.gov/study/NCT00895505) | Phase 3 | ไม่ทราบ | 300 | ใช้ผลตรวจ D-dimer กำหนดระยะเวลาการให้ยาต้านการแข็งตัวของเลือดชนิดรับประทานหลังเกิดหลอดเลือดดำอุดตันโดยไม่มีสาเหตุกระตุ้น (ยังไม่มีผลที่ประกาศ ประชากรเป็นผู้ป่วย VTE ไม่ใช่เฉพาะ Thrombophilia) |

---

## หลักฐานจากวรรณกรรม

**ข้อบ่งใช้อันดับ 1 (ภาวะพร่องฮีพาริน โคแฟกเตอร์ 2)**

| PMID | ปี | ประเภท | วารสาร | ผลลัพธ์หลัก |
|------|-----|------|------|---------|
| [2214444](https://pubmed.ncbi.nlm.nih.gov/2214444/) | 1990 | Case series | Kyobu Geka | รายงานผู้ป่วยหญิงอายุ 14 ปี ลิ่มเลือดในหัวใจห้องล่างขวาจากภาวะพร่อง HC II ในครอบครัว |
| [2033902](https://pubmed.ncbi.nlm.nih.gov/2033902/) | 1991 | Case series | Nihon Kyobu Shikkan Gakkai Zasshi | ผู้ป่วยพร่องแอนติทรอมบินแต่กำเนิด ได้รับ Warfarin 7 ปี แล้วเปลี่ยนเป็นเฮปารินขนาดต่ำ |
| [11570053](https://pubmed.ncbi.nlm.nih.gov/11570053/) | 2001 | Case series | Journal of UOEH | ครอบครัวที่มีลิ่มเลือดหลายราย ผู้ป่วยรายหนึ่งเกิดลิ่มเลือดซ้ำแม้ได้ Warfarin |

**ข้อบ่งใช้อันดับ 4 (Thrombophilia) — เลือกบทความสำคัญ**

| PMID | ปี | ประเภท | วารสาร | ผลลัพธ์หลัก |
|------|-----|------|------|---------|
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Review | JAMA | การวินิจฉัยและรักษาหลอดเลือดดำขาอุดตัน อัตราเกิดซ้ำ 20–36% ใน 10 ปี |
| [39233011](https://pubmed.ncbi.nlm.nih.gov/39233011/) | 2024 | Review | J Thromb Haemost | การใช้ DOAC ป้องกันทุติยภูมิในผู้ป่วย Thrombophilia รุนแรง หลักฐานมาจากการศึกษาแบบ cohort เท่านั้น |
| [39244017](https://pubmed.ncbi.nlm.nih.gov/39244017/) | 2024 | Review | Presse Med | ผลของ Thrombophilia ต่อการดูแล VTE |
| [36485150](https://pubmed.ncbi.nlm.nih.gov/36485150/) | 2022 | Review | Hematology ASH Educ | ประเด็นการใช้ยาต้านการแข็งตัวของเลือดในเอเชีย พบการพร่องโปรตีนเอสและซีบ่อย |
| [12871277](https://pubmed.ncbi.nlm.nih.gov/12871277/) | 2003 | Review | J Thromb Haemost | แนวทางจัดการ Thrombophilia และความไม่แน่นอนเรื่องระยะเวลาให้ยาต้านการแข็งตัวของเลือด |

**ข้อบ่งใช้อื่นที่มีรายงานเด่น**

<!-- review:begin th-lic-20261031-warfarin-1 -->

> **แก้ไขจากการตรวจสอบ (2026-10-31)**: ข้อความเดิมคือ “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย.” ลบออก: ข้อความไม่ตรงกับข้อมูลทะเบียนตำรับยาในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-10-31) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261031-warfarin-1 -->

| PMID | ปี | ประเภท | วารสาร | ผลลัพธ์หลัก |
|------|-----|------|------|---------|
| [29582922](https://pubmed.ncbi.nlm.nih.gov/29582922/) | 2017 | Case series | Hamostaseologie | ผู้ป่วยอายุน้อยพร่องแอนติทรอมบินชนิด IIB เกิดหลอดเลือดดำอุดตัน (อันดับ 3) |
| [8140017](https://pubmed.ncbi.nlm.nih.gov/8140017/) | 1994 | Case series | Postgrad Med J | ผู้ป่วยไมเกรนที่อาการหายระหว่างได้ Warfarin และกลับมาเมื่อใช้ยาหลอก (อันดับ 10) |
| [22222938](https://pubmed.ncbi.nlm.nih.gov/22222938/) | 2012 | Review | Neurol Sci | ผู้ป่วยไมเกรนหายขาดขณะได้ Warfarin และกลับเป็นซ้ำเมื่อหยุดยา |
| [28960288](https://pubmed.ncbi.nlm.nih.gov/28960288/) | 2017 | รายงานผู้ป่วย | Headache | ไมเกรนมีออร่าสงบ 12 ปีขณะใช้ Warfarin กลับมาเมื่อเปลี่ยนเป็น Apixaban |

---

<!-- review:begin th-lt-20261225-warfarin-1 -->

## การทดลองทางคลินิกที่ขึ้นทะเบียนในประเทศไทย

ตารางนี้แสดงการทดลองทางคลินิกแบบมีการแทรกแซง (interventional) ที่ขึ้นทะเบียนใน ClinicalTrials.gov ซึ่งระบุ Warfarin เป็นสิ่งที่ศึกษา และมีสถานที่วิจัยอย่างน้อยหนึ่งแห่งในประเทศไทย ตารางนี้ต่างจากหัวข้อ “หลักฐานจากการทดลองทางคลินิก” ในหน้านี้ ซึ่งกล่าวถึงการทดลองของข้อบ่งใช้ที่โมเดลคาดการณ์ โดยไม่จำกัดประเทศ ส่วนตารางนี้ตอบคำถามว่ายานี้มีการทดลองที่ขึ้นทะเบียนในประเทศไทยหรือไม่ ชื่อการทดลองและชื่อสถานที่วิจัยคัดลอกจากข้อมูลที่ขึ้นทะเบียนไว้ ไม่ได้แปล การขึ้นทะเบียนการทดลองไม่ใช่หลักฐานว่ายาได้ผลกับข้อบ่งใช้นั้น และไม่เปลี่ยนระดับหลักฐานหรือข้อเสนอแนะในหน้านี้

| หมายเลขทะเบียน | ชื่อการทดลอง | ระยะ | สถานะ | จำนวนผู้เข้าร่วม | สถานที่วิจัยในประเทศไทย | ช่วงเวลา |
|------|------|------|------|------|------|------|
| [NCT00781391](https://clinicaltrials.gov/study/NCT00781391) | Global Study to Assess the Safety and Effectiveness of Edoxaban (DU-176b) vs Standard Practice of Dosing With Warfarin in Patients With Atrial Fibrill… | Phase 3 | Completed | 21105 | Bangkok · Chang Mai · Khon Kaen และอีก 4 แห่ง | 2008-11 – 2013-05 |
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.1701 Boehringer Ingelheim Investigational Site · 1160.26.1702 Boehringer Ingelheim Investigational Site · 1160.26.1703 Boehringer Ingelheim Investigational Site และอีก 2 แห่ง | 2005-12 |
| [NCT00403767](https://clinicaltrials.gov/study/NCT00403767) | An Efficacy and Safety Study of Rivaroxaban With Warfarin for the Prevention of Stroke and Non-Central Nervous System Systemic Embolism in Patients Wi… | Phase 3 | Completed | 14269 | Bangkok · Bangkok Noi · Chiang Mai และอีก 3 แห่ง | 2006-12 – 2010-09 |
| [NCT00986154](https://clinicaltrials.gov/study/NCT00986154) | Comparative Investigation of Low Molecular Weight (LMW) Heparin/Edoxaban Tosylate (DU176b) Versus (LMW) Heparin/Warfarin in the Treatment of Symptomat… | Phase 3 | Completed | 8292 | Investigational Site 5200 · Investigational Site 5202 · Investigational Site 5203 | 2009-10 – 2013-04 |
| [NCT00580216](https://clinicaltrials.gov/study/NCT00580216) | Evaluation of Weekly Idrabiotaparinux Sodium Versus Oral Adjusted-dose Warfarin to Prevent Stroke and Systemic Thromboembolic Events in Patients With… | Phase 3 | Terminated | 3773 | Sanofi-Aventis Investigational Site Number 764001 · Sanofi-Aventis Investigational Site Number 764002 · Sanofi-Aventis Investigational Site Number 764003 | 2007-12 – 2010-10 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Siriraj Hospital · Ramathibodi Hospital · Maharaj Nakorn Chiang Mai Hospital และอีก 1 แห่ง | 2014-07-22 – 2017-06-05 |
| [NCT00680186](https://clinicaltrials.gov/study/NCT00680186) | Phase III Study Testing Efficacy & Safety of Oral Dabigatran Etexilate vs Warfarin for 6 m Treatment for Acute Symp Venous Thromboembolism (VTE) | Phase 3 | Completed | 2589 | 1160.46.66007 Boehringer Ingelheim Investigational Site · 1160.46.66010 Boehringer Ingelheim Investigational Site · 1160.46.66001 Boehringer Ingelheim Investigational Site และอีก 4 แห่ง | 2008-04 |
| [NCT00938730](https://clinicaltrials.gov/study/NCT00938730) | A Study Evaluating Safety and Tolerability of YM150 Compared to Warfarin in Subjects With Atrial Fibrillation | Phase 2 | Completed | 1280 | Bangkok · Chiang Mai | 2009-06 – 2010-09 |
| [NCT00448214](https://clinicaltrials.gov/study/NCT00448214) | Direct Factor Xa Inhibitor YM150 for Prevention of Stroke in Subjects With Non-Valvular Atrial Fibrillation | Phase 2 | Completed | 448 | Bangkok · Chiang Mai · Nakhon Ratchasima | 2007-03 – 2008-10 |

แหล่งที่มา: ClinicalTrials.gov (ตัวกรอง AREA[LocationCountry]Thailand AND AREA[StudyType]INTERVENTIONAL) พบ 9 รายการ แสดงในตาราง 9 รายการ เรียงตามระยะการทดลองและจำนวนผู้เข้าร่วม ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lt-20261225-warfarin-1 -->

## ข้อมูลการวางจำหน่ายในประเทศไทย

<!-- licenses:begin -->

| เลขทะเบียน | ผลิตภัณฑ์ | รูปแบบยา | สถานะ |
|------|------|------|------|
| 1A 131/59 | MAFORAN 1MG | COMPRESSED TABLET | คงอยู่ |
| 1A 189/53 | MORFARIN-3 | COMPRESSED TABLET | คงอยู่ |
| 1A 190/53 | MORFARIN-5 | COMPRESSED TABLET | คงอยู่ |
| 1A 81/46 | MAFORAN 2 MG | TABLET | คงอยู่ |
| 1A 82/46 | MAFORAN 4 MG | TABLET | คงอยู่ |
| 1A 97/46 | MAFORAN 3 MG | TABLET | คงอยู่ |
| 1A 98/46 | MAFORAN 5 MG | TABLET | คงอยู่ |
| 1C 10/64 | ORFARIN 3 MG. | TABLET | คงอยู่ |
| 1C 11/64 | ORFARIN 5 MG. | TABLET | คงอยู่ |
| 1A 1039/40 | SIFARIN TABLETS (5 MG) | - | ยกเลิก(8 ธันวาคม 2543) |
| 1A 135/41 | SIFARIN TABLETS (1 MG.) | - | ยกเลิก(5 เมษายน 2545) |
| 1A 219/49 | FARIN 5 MG. TABLET | COMPRESSED TABLET | ยกเลิก |
| 1A 220/49 | FARIN 2 MG. TABLET | COMPRESSED TABLET | ยกเลิก |
| 1A 233/59 | COGULAX-3K | COMPRESSED TABLET | ยกเลิก |
| 1A 259/50 | TUFAM 1 | COMPRESSED TABLET | ยกเลิก(28 กุมภาพันธ์ 2554) |
| 1A 260/50 | TUFAM 2 | COMPRESSED TABLET | ยกเลิก(28 กุมภาพันธ์ 2554) |
| 1A 261/50 | TUFAM 3 | COMPRESSED TABLET | ยกเลิก(24 มีนาคม 2556) |
| 1A 262/50 | TUFAM 4 | COMPRESSED TABLET | ยกเลิก(9 เมษายน 2556) |
| 1A 263/50 | TUFAM 5 | COMPRESSED TABLET | ยกเลิก(7 เมษายน 2558) |
| 1A 267/33 | COGULAX - 5K | COMPRESSED TABLET | ยกเลิก |
| 1A 268/33 | COGULAX - 2K | COMPRESSED TABLET | ยกเลิก |
| 1A 28/61 | WARFARIN GPO (5 MG) | COMPRESSED TABLET | ยกเลิก |
| 1A 32/46 | BEFARIN 2 | COMPRESSED TABLET | ยกเลิก |
| 1A 33/46 | BEFARIN 4 | COMPRESSED TABLET | ยกเลิก |
| 1A 362/45 | BEFARIN 3 | COMPRESSED TABLET | ยกเลิก |
| 1A 396/45 | BEFARIN 5 | COMPRESSED TABLET | ยกเลิก |
| 1A 442/41 | FARIN TABLETS (1 MG) | COMPRESSED TABLET | ยกเลิก(4 มิถุนายน 2545) |
| 1A 443/41 | FARIN TABLETS (2 MG) | COMPRESSED TABLET | ยกเลิก(23 มิถุนายน 2547) |
| 1A 444/41 | FARIN TABLETS (5 MG) | COMPRESSED TABLET | ยกเลิก(23 มิถุนายน 2547) |
| 1A 447/46 | BEFARIN 1 | COMPRESSED TABLET | ยกเลิก(15 กุมภาพันธ์ 2550) |

ตารางนี้แสดงไม่เกิน 30 รายการ (ทะเบียนที่ยังมีผลก่อน) รายการทั้งหมดดูได้ที่ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) ข้อมูลที่ใช้ในรายงานนี้มีทะเบียนตำรับยาทั้งหมด 65 รายการ

<!-- licenses:end -->

---

<!-- review:begin th-lf-20261225-warfarin-1 -->

## สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย

ตารางนี้สร้างโดยโปรแกรมจากข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) ที่ใช้ในรายงานนี้ ข้อมูลของ Warfarin มีทะเบียนตำรับยา 65 รายการ ยังมีผล 9 รายการ และยกเลิกแล้ว 56 รายการ ตัวเลขในตารางนับเฉพาะทะเบียนที่ยังมีผล ข้อความในคอลัมน์รายการคัดลอกจากต้นฉบับของ อย. ไม่ได้แปล

| หมวด | รายการ (ตามต้นฉบับของ อย.) | จำนวนทะเบียนที่ยังมีผล |
|------|------|------|
| รูปแบบยา | TABLET | 6 |
| รูปแบบยา | COMPRESSED TABLET | 3 |
| ประเภทยาตามกฎหมาย | ยาอันตราย | 9 |
| ประเภทสูตร | ยาเดี่ยว | 9 |
| ผู้รับอนุญาต | บริษัท เภสัชกรรมศรีประสิทธิ์ จำกัด | 5 |
| ผู้รับอนุญาต | บริษัท ยูเมด้า จำกัด | 2 |
| ผู้รับอนุญาต | บริษัท โอไรออน ฟาร์มา ไทย จำกัด | 2 |

แหล่งที่มา: ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (pertento) ตามข้อมูลที่ใช้ในรายงานนี้ นับจากทะเบียนที่ยังมีผล 9 รายการ โปรแกรมคำนวณใหม่ทุกครั้งที่ข้อมูลทะเบียนเปลี่ยน ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lf-20261225-warfarin-1 -->

## ข้อพิจารณาด้านความปลอดภัย

- **ปฏิกิริยาระหว่างยา** (พบทั้งหมด 100 รายการ ตัวอย่างที่สำคัญ):
  - ระดับรุนแรง (Major): Acetylsalicylic acid (แอสไพริน), Metronidazole
  - ระดับปานกลาง (Moderate): Ranitidine, Rabeprazole, Doxycycline, Metformin, Amoxicillin, Bupropion, Aprepitant, กลุ่มคอร์ติโคสเตียรอยด์ (Hydrocortisone, Dexamethasone, Betamethasone, Budesonide, Triamcinolone), Mesalazine, Balsalazide, Chenodeoxycholic acid
  - ระดับเล็กน้อย (Minor): Acarbose, Albiglutide, Ascorbic acid
- **ข้อควรระวังจากองค์ความรู้กราฟ (ไม่ใช่ข้อความจากเอกสารกำกับยา)**: ฐานความรู้ TxGNN ระบุโรคที่อาจเป็นข้อห้ามหรือต้องระวัง เช่น ความดันโลหิตสูง โรคตับและตับวาย ภาวะหัวใจล้มเหลว ภาวะไทรอยด์ต่ำ กลุ่มอาการเนโฟรติก ความผิดปกติของการแข็งตัวของเลือด ภาวะโลหิตจาง ไตบกพร่อง ภาวะน้ำดีคั่ง โรคจิตเวช และการติดสารเสพติด
- **ความเสี่ยงที่พบในวรรณกรรม**: ภาวะผิวหนังตายจาก Warfarin (พบน้อย 0.01–0.1%) และความเสี่ยงเลือดออกจากปฏิกิริยากับยาอื่น เช่น Danazol

คำเตือนและข้อห้ามใช้จากเอกสารกำกับยาฉบับไทยยังไม่มีข้อมูล กรุณาดูข้อมูลความปลอดภัยในเอกสารกำกับยา

---

## สรุปและขั้นตอนถัดไป

**การตัดสินใจ: Hold** (สำหรับข้อบ่งใช้อันดับ 1 ที่ใช้ในตารางภาพรวม)

**เหตุผล:**
- ข้อบ่งใช้อันดับ 1 มีเพียงรายงานผู้ป่วย 3 ฉบับ ไม่มีการทดลองทางคลินิก และ Warfarin เป็นยาที่ใช้ในผู้ป่วยกลุ่มนี้อยู่แล้ว จึงไม่ถือเป็นข้อบ่งใช้ใหม่ที่ชัดเจน
- ยังขาดข้อมูลความปลอดภัยจากเอกสารกำกับยา ซึ่งเป็นช่องว่างข้อมูลระดับสำคัญที่ขัดขวางการคัดกรองความปลอดภัย
- ในภาพรวม **Thrombophilia (อันดับ 4)** เป็นข้อบ่งใช้ที่มีหลักฐานดีที่สุด (L3, Proceed with Guardrails) ส่วนไมเกรนและภาวะพร่องแอนติทรอมบินเป็นเพียงคำถามวิจัย (Research Question) ข้อบ่งใช้อื่นให้ Hold

<!-- review:begin th-lic-20261106-warfarin-2 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “ใบอนุญาตในไทยถูกยกเลิกทั้งหมด และยังขาดข้อมูลความปลอดภัยจากเอกสารกำกับยา” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-warfarin-2 -->

**หากต้องการดำเนินการต่อต้อง:**
- ดาวน์โหลดและตรวจสอบเอกสารกำกับยาจากเว็บไซต์ อย. ไทย เพื่อให้ได้คำเตือนและข้อห้ามใช้
- รวบรวมข้อมูลกลไกการออกฤทธิ์จาก DrugBank
- ตรวจสอบสถานะทะเบียนยาในไทย และความพร้อมของผลิตภัณฑ์ทดแทน
- สำหรับ Thrombophilia: ติดตามผลการทดลอง NCT00895505 และเปรียบเทียบกับ DOAC ซึ่งปัจจุบันเป็นยาทางเลือกแรกในการป้องกัน VTE ทุติยภูมิ
- วางแผนติดตามความปลอดภัย (INR, อาการเลือดออก) และตรวจสอบปฏิกิริยาระหว่างยา โดยเฉพาะแอสไพรินและ Metronidazole

<!-- review:begin th-lic-20261106-warfarin-3 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “(ปัจจุบันยกเลิกทั้งหมด) และความพร้อมของผลิตภัณฑ์ทดแทน” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-warfarin-3 -->

<!-- review:begin log -->

## บันทึกการตรวจสอบ

ด้านล่างคือบันทึกการตรวจสอบของหน้านี้ ซึ่งตรวจสอบกับข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) การแก้ไขจำกัดเฉพาะข้อเท็จจริงพื้นฐาน ไม่ได้เขียนการคาดการณ์ของโมเดล ระดับหลักฐาน หรือข้อสรุปใหม่ ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกจากเอกสารกำกับยาทางการหรือฐานข้อมูลที่อ้างถึง (พร้อมคำแปลอย่างไม่เป็นทางการ)

| วันที่ตรวจสอบ | รายการ | การดำเนินการ | แหล่งที่มา |
|------|------|------|------|
| 2026-10-31 | ลบออก: “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “ใบอนุญาตในไทยถูกยกเลิกทั้งหมด และ” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “ปัจจุบันยกเลิกทั้งหมด” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-19 | ข้อความ “ไม่มีข้อมูลกลไกการออกฤทธิ์” ถูกแทนที่ด้วยข้อความจากเอกสารกำกับยาของสหรัฐฯ | ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกพร้อมแหล่งที่มา | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |
| 2026-12-25 | การทดลองที่ขึ้นทะเบียนในประเทศไทย 9 รายการ (คัดจาก ClinicalTrials.gov ตามประเทศของสถานที่วิจัย) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ClinicalTrials.gov](https://clinicaltrials.gov/) |
| 2026-12-25 | สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย (นับจากทะเบียนที่ยังมีผล 9 รายการ) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) |

<!-- review:end log -->

## ข้อจำกัดความรับผิดชอบ

เนื้อหานี้จัดทำขึ้นเพื่อการวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์
จำเป็นต้องมีการตรวจสอบทางคลินิกก่อนนำไปใช้ทางคลินิก

---

