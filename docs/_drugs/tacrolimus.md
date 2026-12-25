---
layout: default
title: Tacrolimus
parent: หลักฐานระดับสูง (L1-L2)
nav_order: 145
evidence_level: L2
indication_count: 2
last_modified_at: 2026-11-24
description: "Tacrolimus: ข้อบ่งใช้ใหม่ที่คาดการณ์ ผื่นผิวหนังอักเสบเซบอร์ริก (Seborrheic Dermatitis) (ระดับหลักฐาน L2) ข้อบ่งใช้เดิม: ป้องกันการปฏิเสธอวัยวะ"
monitor_inn: "Tacrolimus"
predicted_indications: ["seborrheic dermatitis", "parapsoriasis"]
---

# Tacrolimus
{: .fs-9 }

ระดับหลักฐาน: **L2** | ข้อบ่งใช้ที่คาดการณ์: **2** รายการ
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

## Tacrolimus: จากการป้องกันการปฏิเสธอวัยวะสู่ผื่นผิวหนังอักเสบเซบอร์ริก (Seborrheic Dermatitis)
{: .text-alpha }

## สรุปสั้นๆ

Tacrolimus เดิมใช้ป้องกันการปฏิเสธอวัยวะหลังการปลูกถ่าย โมเดล TxGNN คาดการณ์ว่ายานี้อาจมีผลต่อ **ผื่นผิวหนังอักเสบเซบอร์ริก (Seborrheic Dermatitis)** ปัจจุบันมี **การทดลองทางคลินิก 2 รายการ** (Phase 3 และ Phase 4 ที่เสร็จสิ้นแล้วทั้งคู่) และ **วรรณกรรม 20 ฉบับ** สนับสนุนแนวทางนี้ หลักฐานทั้งหมดเป็นการใช้ยาแบบ **ขี้ผึ้งทาผิวหนัง** ซึ่งต่างจากรูปแบบที่เคยขึ้นทะเบียนในไทย (แคปซูลรับประทาน)

---

## ภาพรวมฉบับย่อ

| รายการ | เนื้อหา |
|------|------|
| ข้อบ่งใช้เดิม | ป้องกันการปฏิเสธอวัยวะ |
| ข้อบ่งใช้ใหม่ที่ทำนาย | ผื่นผิวหนังอักเสบเซบอร์ริก (Seborrheic Dermatitis) |
| คะแนนการทำนาย TxGNN | 0.9926 |
| ระดับหลักฐาน | L2 (มี Phase 3 ที่เสร็จสิ้น 1 รายการ ยังไม่ถึงเกณฑ์ L1 ที่ต้องมี ≥2 รายการ) |
| สถานะการวางจำหน่ายในไทย | วางจำหน่าย (ทะเบียนที่ยังมีผล 29 จาก 48 รายการ) |
| จำนวนทะเบียนตำรับยา | 48 รายการ (ยังมีผล 29) |
| คำแนะนำในการตัดสินใจ | Proceed with Guardrails |

---

## ทำไมการคาดการณ์นี้จึงสมเหตุสมผล?

ตามหัวข้อ “Mechanism of Action” ในเอกสารกำกับยาที่ได้รับอนุมัติจาก FDA สหรัฐอเมริกา (Prescribing Information) ของ Tacrolimus (คำแปลอย่างไม่เป็นทางการ): “Tacrolimus จับกับโปรตีนภายในเซลล์ คือ FKBP-12 จากนั้นจะเกิดสารเชิงซ้อนของ tacrolimus-FKBP-12, แคลเซียม, calmodulin และ calcineurin (เอนไซม์ภายในเซลล์ที่พบได้ทั่วไปในสัตว์เลี้ยงลูกด้วยนม) และการทำงานของ phosphatase ของ calcineurin จะถูกยับยั้ง” ต้นฉบับภาษาอังกฤษ: "Tacrolimus binds to an intracellular protein, FKBP-12. A complex of tacrolimus-FKBP-12, calcium, calmodulin, and calcineurin (an ubiquitous mammalian intracellular enzyme) is then formed and the phosphatase activity of calcineurin inhibited." ([DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7) ฉบับวันที่ 2025-02-26 เข้าถึงเมื่อ 2026-11-19) ตามความรู้ทางเภสัชวิทยาทั่วไป Tacrolimus เป็นยากลุ่มยับยั้งแคลซินิวริน (calcineurin inhibitor) ที่ใช้ป้องกันการปฏิเสธอวัยวะผ่านการกดการทำงานของเซลล์ T

ยับยั้งแคลซินิวรินจะปิดกั้นสัญญาณ NFAT ทำให้เซลล์ T ถูกกระตุ้นได้น้อยลง และหลั่งไซโตไคน์ที่ก่อการอักเสบลดลง ผื่นผิวหนังอักเสบเซบอร์ริกเป็นโรคผิวหนังอักเสบเรื้อรังที่กำเริบเป็นระยะ พบบ่อยที่ใบหน้าและหนังศีรษะ จึงมีองค์ประกอบของการอักเสบที่กลไกนี้น่าจะช่วยลดได้ งานทบทวนวรรณกรรมเกี่ยวกับยากลุ่มนี้ในโรคดังกล่าวก็อธิบายไว้ในแนวเดียวกัน

การเชื่อมโยงนี้อิงเภสัชวิทยาของยากลุ่มยับยั้งแคลซินิวรินเป็นหลัก ไม่ได้อิงข้อมูลกลไกของยาในฐานข้อมูลโดยตรง

<!-- review:begin th-lic-20261031-tacrolimus-1 -->

> **แก้ไขจากการตรวจสอบ (2026-10-31)**: ข้อความเดิมคือ “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย.” ลบออก: ข้อความไม่ตรงกับข้อมูลทะเบียนตำรับยาในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-10-31) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261031-tacrolimus-1 -->

---

## หลักฐานจากการทดลองทางคลินิก

| หมายเลขการทดลอง | ระยะ | สถานะ | จำนวนผู้เข้าร่วม | ผลลัพธ์หลัก |
|---------|------|------|------|---------|
| [NCT02004860](https://clinicaltrials.gov/study/NCT02004860) | Phase 3 | เสร็จสิ้น | 120 | ขี้ผึ้ง Tacrolimus (Protopic) เพื่อการรักษาต่อเนื่องในผื่นเซบอร์ริกรุนแรงบนใบหน้าผู้ใหญ่ มุ่งลดการกำเริบ ยืดระยะสงบ และลดการใช้สเตียรอยด์ทา (บทสรุปของการทดลองไม่ได้ระบุผลลัพธ์) |
| [NCT01591070](https://clinicaltrials.gov/study/NCT01591070) | Phase 4 | เสร็จสิ้น | 104 | ทดสอบการใช้ Tacrolimus 0.1% แบบเชิงรุก สัปดาห์ละ 1-2 ครั้ง ว่าช่วยคงภาวะสงบและลดการกำเริบของผื่นเซบอร์ริกบนใบหน้าผู้ใหญ่ได้หรือไม่ (บทสรุปของการทดลองไม่ได้ระบุผลลัพธ์) |

---

## หลักฐานจากวรรณกรรม

| PMID | ปี | ประเภท | วารสาร | ผลลัพธ์หลัก |
|------|-----|------|------|---------|
| [27804089](https://pubmed.ncbi.nlm.nih.gov/27804089/) | 2017 | Meta-analysis | Am J Clin Dermatol | ทบทวนอย่างเป็นระบบเรื่องการรักษาผื่นเซบอร์ริกบนใบหน้าด้วยยาทา ยากลุ่มหลักคือยาต้านเชื้อรา ยาละลายขุย และคอร์ติโคสเตียรอยด์ |
| [19222250](https://pubmed.ncbi.nlm.nih.gov/19222250/) | 2009 | Review | Am J Clin Dermatol | ทบทวนบทบาทของยายับยั้งแคลซินิวรินชนิดทาในผื่นเซบอร์ริก สรุปว่าเป็นทางเลือกที่ปลอดภัยแทนคอร์ติโคสเตียรอยด์ซึ่งมีข้อจำกัดจากผลข้างเคียงระยะยาว |
| [26512166](https://pubmed.ncbi.nlm.nih.gov/26512166/) | 2015 | Cohort | Ann Dermatol | การรักษาต่อเนื่องผื่นเซบอร์ริกบนใบหน้าด้วย Tacrolimus ขี้ผึ้ง 0.1% โดยอิงแนวทางที่ใช้ในโรคผิวหนังภูมิแพ้ |
| [24171300](https://pubmed.ncbi.nlm.nih.gov/24171300/) | 2013 | ไม่ระบุ (การศึกษาทางคลินิกในผู้ป่วย 60 ราย) | Ann Parasitol | เปรียบเทียบประสิทธิภาพของ Sertaconazole 2% ครีมกับ Tacrolimus 0.03% ครีมในผื่นเซบอร์ริก |
| [19213227](https://pubmed.ncbi.nlm.nih.gov/19213227/) | 2009 | Review | J Drugs Dermatol | ภาพรวมสถานการณ์และแนวทางการรักษาผื่นเซบอร์ริกบนใบหน้า |
| [17685874](https://pubmed.ncbi.nlm.nih.gov/17685874/) | 2007 | Review | Expert Opin Investig Drugs | ทบทวนบทบาทใหม่ของ Tacrolimus ชนิดทา ซึ่งมีผลข้างเคียงน้อยและดูดซึมเข้าสู่ร่างกายน้อยมาก |
| [11770914](https://pubmed.ncbi.nlm.nih.gov/11770914/) | 2001 | ไม่ระบุ | Semin Cutan Med Surg | รวบรวมประสบการณ์ใช้ Tacrolimus และ Pimecrolimus ชนิดทาในโรคอื่น รวมถึงผื่นเซบอร์ริก |
| [31476936](https://pubmed.ncbi.nlm.nih.gov/31476936/) | 2019 | ไม่ระบุ | J Cutan Med Surg | ทบทวนการใช้ยายับยั้งแคลซินิวรินชนิดทานอกข้อบ่งใช้ในโรคผิวหนังหลายชนิด |
| [15461548](https://pubmed.ncbi.nlm.nih.gov/15461548/) | 2004 | Review | Expert Opin Pharmacother | ทบทวน Tacrolimus ขี้ผึ้งในโรคผิวหนังภูมิแพ้และโรคผิวหนังอักเสบอื่นๆ |
| [39219446](https://pubmed.ncbi.nlm.nih.gov/39219446/) | 2024 | Meta-analysis | Clin Exp Allergy | Cochrane network meta-analysis ของยาทาต้านการอักเสบในโรคผิวหนังภูมิแพ้ (เป็นหลักฐานทางอ้อม ไม่ได้ศึกษาผื่นเซบอร์ริกโดยตรง) |

---

<!-- review:begin th-lt-20261225-tacrolimus-1 -->

## การทดลองทางคลินิกที่ขึ้นทะเบียนในประเทศไทย

ตารางนี้แสดงการทดลองทางคลินิกแบบมีการแทรกแซง (interventional) ที่ขึ้นทะเบียนใน ClinicalTrials.gov ซึ่งระบุ Tacrolimus เป็นสิ่งที่ศึกษา และมีสถานที่วิจัยอย่างน้อยหนึ่งแห่งในประเทศไทย ตารางนี้ต่างจากหัวข้อ “หลักฐานจากการทดลองทางคลินิก” ในหน้านี้ ซึ่งกล่าวถึงการทดลองของข้อบ่งใช้ที่โมเดลคาดการณ์ โดยไม่จำกัดประเทศ ส่วนตารางนี้ตอบคำถามว่ายานี้มีการทดลองที่ขึ้นทะเบียนในประเทศไทยหรือไม่ ชื่อการทดลองและชื่อสถานที่วิจัยคัดลอกจากข้อมูลที่ขึ้นทะเบียนไว้ ไม่ได้แปล การขึ้นทะเบียนการทดลองไม่ใช่หลักฐานว่ายาได้ผลกับข้อบ่งใช้นั้น และไม่เปลี่ยนระดับหลักฐานหรือข้อเสนอแนะในหน้านี้

| หมายเลขทะเบียน | ชื่อการทดลอง | ระยะ | สถานะ | จำนวนผู้เข้าร่วม | สถานที่วิจัยในประเทศไทย | ช่วงเวลา |
|------|------|------|------|------|------|------|
| [NCT01333410](https://clinicaltrials.gov/study/NCT01333410) | Comparison of Efficacy and Safety of 0.1% Tacrolimus and 0.1% Mometasone Furoate for Adult Vitiligo | Phase 4 | Unknown | 30 | Department of Dermatology, Faculty of Medicine Siriraj Hospital | 2009-06 – 2013-12 |
| [NCT01114529](https://clinicaltrials.gov/study/NCT01114529) | Efficacy, Safety and Evolution of Cardiovascular Parameters in Renal Transplant Recipients | Phase 3 | Completed | 828 | Novartis Investigative Site | 2010-08-09 – 2014-10-30 |
| [NCT01068054](https://clinicaltrials.gov/study/NCT01068054) | Efficacy Study of FK-506 and Cyclosporine in Vernal Keratoconjunctivits (VKC) | Phase 2/3 | Completed | 24 | Faculty of Medicine Siriraj Hospital | 2003-06 – 2005-05 |
| [NCT01580865](https://clinicaltrials.gov/study/NCT01580865) | Comparison Between Tacrolimus (TAC) and Mycophenolate Mofetil (MMF) for Induction of Remission in Lupus Nephritis | N/A | Completed | 84 | Ramathibodi Hospital | 2012-05 – 2017-03 |
| [NCT02091973](https://clinicaltrials.gov/study/NCT02091973) | MicroRNA Expression in Everolimus-based Versus Tacrolimus-based Regimens in Kidney Transplantation | N/A | Unknown | 50 | Chulalongkorn University | 2010-06 – 2015-12 |
| [NCT04542733](https://clinicaltrials.gov/study/NCT04542733) | The Efficacy of Everolimus With Reduced-dose Tacrolimus Versus Reduced-dose Tacrolimus and Leflunomide in Treatment of BK Virus Infection in Kidney Tr… | N/A | Active Not Recruiting | 50 | King Chulalongkorn Memorial Hospital | 2023-06-15 – 2028-07 |

แหล่งที่มา: ClinicalTrials.gov (ตัวกรอง AREA[LocationCountry]Thailand AND AREA[StudyType]INTERVENTIONAL) พบ 6 รายการ แสดงในตาราง 6 รายการ เรียงตามระยะการทดลองและจำนวนผู้เข้าร่วม ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lt-20261225-tacrolimus-1 -->

## ข้อมูลการวางจำหน่ายในประเทศไทย

<!-- licenses:begin -->

| เลขทะเบียน | ผลิตภัณฑ์ | รูปแบบยา | สถานะ |
|------|------|------|------|
| 1C 1/50 (N) | PROGRAF (CONCENTRATE FOR INFUSION 5 MG/ML) | STERILE SOLUTION | คงอยู่ |
| 1C 120/68 (NG) | ADOPORT (0.5 MG) | CAPSULE, HARD | คงอยู่ |
| 1C 121/68 (NG) | ADOPORT (1MG) | CAPSULE, HARD | คงอยู่ |
| 1C 122/68 (NG) | ADOPORT (5MG) | CAPSULE, HARD | คงอยู่ |
| 1C 15140/65 (NG) | TACROLIMUS ER LOTUS 3 | PROLONGED-RELEASE CAPSULE, HARD | คงอยู่ |
| 1C 15172/63 (NG) | TACROLIMUS ER LOTUS 0.5 | PROLONGED-RELEASE CAPSULE, HARD | คงอยู่ |
| 1C 15173/63 (NG) | TACROLIMUS ER LOTUS 1 | PROLONGED-RELEASE CAPSULE, HARD | คงอยู่ |
| 1C 2/50 (N) | PROGRAF ( CAPSULES 0.5 MG) | CAPSULE HARD | คงอยู่ |
| 1C 24/60 (NB) | PROTOPIC OINTMENT 0.03% | OINTMENT | คงอยู่ |
| 1C 25/60 (NB) | PROTOPIC OINTMENT 0.1% | OINTMENT | คงอยู่ |
| 1C 3/50 (N) | PROGRAF (CAPSULES 1 MG) | CAPSULE HARD | คงอยู่ |
| 1C 41/66 (NG) | SALVADO 5 | CAPSULE, HARD | คงอยู่ |
| 1C 42/66 (NG) | SALVADO 1 | CAPSULE, HARD | คงอยู่ |
| 1C 43/66 (NG) | SALVADO 0.5 | CAPSULE, HARD | คงอยู่ |
| 1C 50/60 (NB) | ADVAGRAF 3 MG | PROLONGED-RELEASE CAPSULE,HARD | คงอยู่ |
| 1C 53/66 (NG) | TACROGRAF 0.5 | CAPSULE, HARD | คงอยู่ |
| 1C 54/66 (NG) | TACROGRAF 1 | CAPSULE, HARD | คงอยู่ |
| 1C 55/66 (NG) | TACROGRAF 5 | CAPSULE, HARD | คงอยู่ |
| 1C 7/54 (NB) | ADVAGRAF(R) 0.5 MG | SUSTAINED RELEASE CAPSULE | คงอยู่ |
| 1C 7/54 (NBC) | ADVAGRAF(R) 0.5 MG | SUSTAINED RELEASE CAPSULE | ปลด SMP(11 ตุลาคม 2559) |
| 1C 72/66 (NG) | DAILIPORT (3 MG) | PROLONGED-RELEASE CAPSULE, HARD | คงอยู่ |
| 1C 73/66 (NG) | DAILIPORT (1 MG) | PROLONGED-RELEASE CAPSULE, HARD | คงอยู่ |
| 1C 74/66 (NG) | DAILIPORT (0.5 MG) | PROLONGED-RELEASE CAPSULE, HARD | คงอยู่ |
| 1C 8/54 (NB) | ADVAGRAF(R) 1 MG | SUSTAINED RELEASE CAPSULE | คงอยู่ |
| 1C 8/54 (NBC) | ADVAGRAF(R) 1 MG | SUSTAINED RELEASE CAPSULE | ปลด SMP(11 ตุลาคม 2559) |
| 1C 81/68 (NG) | TACROCORD 0.5 | CAPSULE, HARD | คงอยู่ |
| 1C 82/68 (NG) | TACROCORD 1 | CAPSULE, HARD | คงอยู่ |
| 1C 83/68 (NG) | TACROCORD 5 | CAPSULE, HARD | คงอยู่ |
| 1C 9/54 (NBC) | ADVAGRAF(R) 5 MG | SUSTAINED RELEASE CAPSULE | ปลด SMP(11 ตุลาคม 2559) |
| 1B 1/54 (NB) | PROGRAF (CONCENTRATE FOR INFUSION 5 MG/ML) | STERILE SOLUTION | ยกเลิก |

ตารางนี้แสดงไม่เกิน 30 รายการ (ทะเบียนที่ยังมีผลก่อน) รายการทั้งหมดดูได้ที่ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) ข้อมูลที่ใช้ในรายงานนี้มีทะเบียนตำรับยาทั้งหมด 48 รายการ

<!-- licenses:end -->

หมายเหตุ: ข้อมูลที่รวบรวมไว้ไม่พบผลิตภัณฑ์ Tacrolimus ชนิดทาที่ขึ้นทะเบียนในไทย

<!-- review:begin th-lic-20261106-tacrolimus-2 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “ใบอนุญาตนี้อยู่ในสถานะ **ยกเลิกแล้ว** และข้อมูลที่รวบรวมไว้ไม่พบผลิตภัณฑ์” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-tacrolimus-2 -->

---

<!-- review:begin th-lf-20261225-tacrolimus-1 -->

## สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย

ตารางนี้สร้างโดยโปรแกรมจากข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) ที่ใช้ในรายงานนี้ ข้อมูลของ Tacrolimus มีทะเบียนตำรับยา 48 รายการ ยังมีผล 29 รายการ และยกเลิกแล้ว 19 รายการ ตัวเลขในตารางนับเฉพาะทะเบียนที่ยังมีผล ข้อความในคอลัมน์รายการคัดลอกจากต้นฉบับของ อย. ไม่ได้แปล

| หมวด | รายการ (ตามต้นฉบับของ อย.) | จำนวนทะเบียนที่ยังมีผล |
|------|------|------|
| รูปแบบยา | CAPSULE, HARD | 12 |
| รูปแบบยา | PROLONGED-RELEASE CAPSULE, HARD | 6 |
| รูปแบบยา | SUSTAINED RELEASE CAPSULE | 5 |
| รูปแบบยา | CAPSULE HARD | 2 |
| รูปแบบยา | OINTMENT | 2 |
| รูปแบบยา | STERILE SOLUTION | 1 |
| รูปแบบยา | PROLONGED-RELEASE CAPSULE,HARD | 1 |
| ประเภทยาตามกฎหมาย | ยาควบคุมพิเศษ | 29 |
| ประเภทสูตร | ยาเดี่ยว | 29 |
| ผู้รับอนุญาต | บริษัท แอสเทลลัส ฟาร์มา (ไทยแลนด์) จำกัด | 9 |
| ผู้รับอนุญาต | บริษัท แซนดอส (ประเทศไทย) จำกัด | 6 |
| ผู้รับอนุญาต | บริษัท โลตัส ฟาร์มาซูติคอล (ประเทศไทย) จำกัด | 3 |
| ผู้รับอนุญาต | บริษัท สยามไบโอไซเอนซ์ จำกัด | 3 |
| ผู้รับอนุญาต | บริษัท เบอร์ลินฟาร์มาซูติคอลอินดัสตรี้ จำกัด | 3 |
| ผู้รับอนุญาต | อื่น ๆ อีก 2 รายการ | 5 |

แหล่งที่มา: ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (pertento) ตามข้อมูลที่ใช้ในรายงานนี้ นับจากทะเบียนที่ยังมีผล 29 รายการ โปรแกรมคำนวณใหม่ทุกครั้งที่ข้อมูลทะเบียนเปลี่ยน ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lf-20261225-tacrolimus-1 -->

## ข้อพิจารณาด้านความปลอดภัย

**ปฏิกิริยาระหว่างยา** จากฐานข้อมูล DDInter พบคู่ปฏิกิริยาทั้งหมด 100 รายการ ตัวอย่างที่ระดับ **รุนแรง (Major)** ได้แก่
- Amphotericin B (รวมชนิด lipid complex)
- Loperamide
- Mesalazine
- Balsalazide
- Omeprazole

ตัวอย่างที่ระดับ **ปานกลาง (Moderate)** ได้แก่
- ยาเบาหวาน เช่น Metformin, Pioglitazone, Acarbose, Alogliptin, Albiglutide
- คอร์ติโคสเตียรอยด์ เช่น Hydrocortisone, Dexamethasone, Betamethasone, Triamcinolone, Budesonide
- Famotidine, Rabeprazole, Aprepitant, Metronidazole

ข้อมูลนี้ไม่ได้แยกตามรูปแบบยา ในรูปแบบทา การดูดซึมเข้าสู่ร่างกายต่ำมาก ตามที่วรรณกรรมรายงาน ความเสี่ยงจึงน่าจะต่างจากการใช้รับประทาน

**โรคที่กราฟความรู้ (TxGNN/PrimeKG) ระบุว่าเป็นข้อห้ามใช้** ข้อมูลนี้มาจากความสัมพันธ์ในกราฟความรู้ ไม่ใช่ข้อความจากเอกสารกำกับยา จึงใช้เป็นสัญญาณเตือนเบื้องต้นเท่านั้น ตัวอย่างเช่น
- โรคหัวใจและหลอดเลือด: ความดันโลหิตสูง, กลุ่มอาการ QT ยาว, torsades de pointes
- โรคตับและไต: ตับวาย, โรคไต
- โรคเมตาบอลิก: น้ำตาลในเลือดสูง, เบาหวาน, ภาวะคีโตแอซิโดซิสจากเบาหวาน
- การติดเชื้อ: โรคติดเชื้อ, เริม, งูสวัด, ไวรัส Epstein-Barr, PML
- มะเร็งและโรคระบบน้ำเหลือง: มะเร็ง, ลิมโฟมา, ลิมโฟมาในระบบประสาทส่วนกลาง
- ระบบประสาท: โรคลมชัก, ภาวะสับสน (delirium), กลุ่มอาการ posterior leukoencephalopathy

**ข้อสังเกตจากวรรณกรรม** บทความทบทวนเรื่อง tinea incognito ระบุว่ายากดภูมิคุ้มกันชนิดทา รวมถึง Tacrolimus อาจทำให้ลักษณะของโรคเชื้อราที่ผิวหนังเปลี่ยนไป และอาจวินิจฉัยพลาดหรือล่าช้า โดยเฉพาะเมื่อมีลักษณะคล้ายผื่นเซบอร์ริก

คำเตือนหลักและข้อห้ามใช้จากเอกสารกำกับยาไทยยังไม่มีข้อมูล กรุณาดูข้อมูลความปลอดภัยในเอกสารกำกับยา

---

## สรุปและขั้นตอนถัดไป

**การตัดสินใจ: Proceed with Guardrails**

**เหตุผล:**
- มีการทดลอง Phase 3 ที่เสร็จสิ้นแล้ว (NCT02004860) และ Phase 4 (NCT01591070) ที่ทดสอบ Tacrolimus ขี้ผึ้งในผื่นเซบอร์ริกโดยตรง และมีวรรณกรรมทบทวนสนับสนุน ซึ่งเพียงพอต่อการดำเนินการต่อ
- ยังติดข้อจำกัดสำคัญ คือมีการทดลอง Phase 3 เพียง 1 รายการ รูปแบบยาที่ศึกษา (ขี้ผึ้งทา) ต่างจากรูปแบบที่เคยขึ้นทะเบียนในไทย (แคปซูล)

<!-- review:begin th-lic-20261106-tacrolimus-3 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “(แคปซูล) และใบอนุญาตเดิมถูกยกเลิกแล้ว” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-tacrolimus-3 -->

**หากต้องการดำเนินการต่อต้อง:**
- ตรวจสอบสถานะทะเบียนของผลิตภัณฑ์ Tacrolimus ชนิดทาในไทย และดูแนวทางการขออนุมัติข้อบ่งใช้ใหม่
- ดาวน์โหลดและวิเคราะห์เอกสารกำกับยาจาก อย. ไทย เพื่อให้ได้คำเตือนและข้อห้ามใช้ที่เป็นทางการ
- เก็บผลลัพธ์ประสิทธิภาพและความปลอดภัยจากการทดลอง NCT02004860 และ NCT01591070 มาประเมินโดยละเอียด เนื่องจากบทสรุปของการทดลองไม่ได้ระบุผลลัพธ์
- เก็บข้อมูลกลไกการออกฤทธิ์โดยละเอียดจาก DrugBank
- วางแผนติดตามความปลอดภัย โดยเฉพาะการติดเชื้อที่ผิวหนัง และการวินิจฉัยแยกโรคเชื้อรา (tinea incognito)

<!-- review:begin log -->

## บันทึกการตรวจสอบ

ด้านล่างคือบันทึกการตรวจสอบของหน้านี้ ซึ่งตรวจสอบกับข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) การแก้ไขจำกัดเฉพาะข้อเท็จจริงพื้นฐาน ไม่ได้เขียนการคาดการณ์ของโมเดล ระดับหลักฐาน หรือข้อสรุปใหม่ ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกจากเอกสารกำกับยาทางการหรือฐานข้อมูลที่อ้างถึง (พร้อมคำแปลอย่างไม่เป็นทางการ)

| วันที่ตรวจสอบ | รายการ | การดำเนินการ | แหล่งที่มา |
|------|------|------|------|
| 2026-10-31 | ลบออก: “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “ใบอนุญาตนี้อยู่ในสถานะ **ยกเลิกแล้ว** และ” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “และใบอนุญาตเดิมถูกยกเลิกแล้ว” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-19 | ข้อความ “ไม่มีข้อมูลกลไกการออกฤทธิ์” ถูกแทนที่ด้วยข้อความจากเอกสารกำกับยาของสหรัฐฯ | ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกพร้อมแหล่งที่มา | [DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7) |
| 2026-12-25 | การทดลองที่ขึ้นทะเบียนในประเทศไทย 6 รายการ (คัดจาก ClinicalTrials.gov ตามประเทศของสถานที่วิจัย) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ClinicalTrials.gov](https://clinicaltrials.gov/) |
| 2026-12-25 | สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย (นับจากทะเบียนที่ยังมีผล 29 รายการ) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) |

<!-- review:end log -->

## ข้อจำกัดความรับผิดชอบ

เนื้อหานี้จัดทำขึ้นเพื่อการวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์
จำเป็นต้องมีการตรวจสอบทางคลินิกก่อนนำไปใช้ทางคลินิก

---

