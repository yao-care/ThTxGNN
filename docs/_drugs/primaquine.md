---
layout: default
title: Primaquine
parent: เฉพาะการคาดการณ์ (L5)
nav_order: 129
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Primaquine"
predicted_indications: ["myiasis", "furuncular myiasis", "wound myiasis", "creeping myiasis", "toxoplasmosis", "nocardiosis", "pneumocystosis"]
description: "Primaquine: ข้อบ่งใช้ใหม่ที่คาดการณ์ โรคตัวอ่อนแมลงวันไชเนื้อ (myiasis) (ระดับหลักฐาน L5) ทะเบียนตำรับยาในระบบของ อย.: 6 รายการ (ยังมีผล 1)"
---

# Primaquine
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

## Primaquine: โรคตัวอ่อนแมลงวันไชเนื้อ (myiasis)
{: .text-alpha }

## สรุปสั้นๆ

Primaquine เป็นยาในกลุ่ม 8-aminoquinoline ที่เดิมใช้รักษา **มาลาเรีย** โมเดล TxGNN คาดการณ์ว่ายานี้อาจมีผลต่อ **โรคตัวอ่อนแมลงวันไชเนื้อ (Myiasis)** ด้วยคะแนนสูงมาก แต่ข้อมูลที่รวบรวมสำหรับรายงานนี้ **ไม่พบการทดลองทางคลินิกและไม่พบวรรณกรรมสนับสนุนเลย** การคาดการณ์นี้จึงอยู่ในระดับการทำนายจากโมเดลเท่านั้น

---

## ภาพรวมฉบับย่อ

| รายการ | เนื้อหา |
|------|------|
| ข้อบ่งใช้เดิม | ไม่มีบันทึกในข้อมูลท้องถิ่น |
| ข้อบ่งใช้ใหม่ที่ทำนาย | โรคตัวอ่อนแมลงวันไชเนื้อ (myiasis) |
| คะแนนการทำนาย TxGNN | 0.9976 |
| ระดับหลักฐาน | L5 |
| สถานะการวางจำหน่ายในไทย | วางจำหน่าย (ทะเบียนที่ยังมีผล 1 จาก 6 รายการ) |
| จำนวนทะเบียนตำรับยา | 6 รายการ (ยังมีผล 1) |
| คำแนะนำในการตัดสินใจ | Hold |

---

## ทำไมการคาดการณ์นี้จึงสมเหตุสมผล?

ตามหัวข้อ “Mechanism of Action” ในเอกสารกำกับยาที่ได้รับอนุมัติจาก FDA สหรัฐอเมริกา (Prescribing Information) ของ Primaquine (คำแปลอย่างไม่เป็นทางการ): “Primaquine phosphate เป็นยาต้านมาลาเรียกลุ่ม 8-aminoquinoline กลไกการออกฤทธิ์ยังไม่เป็นที่ยืนยันอย่างสมบูรณ์ สมมติฐานหลักคือการยับยั้งระบบไมโทคอนเดรียของปรสิตระยะพัก และภาวะเครียดออกซิเดชันที่เกิดจากเมแทบอไลต์ที่ว่องไวต่อปฏิกิริยาในเซลล์ที่ติดเชื้อ” ต้นฉบับภาษาอังกฤษ: "Primaquine phosphate is an 8-aminoquinoline antimalarial drug. The mechanism of action has not been fully established. The major assumptions are an inhibition of the mitochondrial system of dormant parasites, and an oxidative stress generated through reactive metabolites in infected cells." ([DailyMed: primaquine phosphate prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1bfbf4ae-81b8-4160-a00d-6322aadd4b59) ฉบับวันที่ 2026-02-11 เข้าถึงเมื่อ 2026-11-19) ตามข้อมูลที่ทราบ Primaquine เป็นยาต้านปรสิตกลุ่ม 8-aminoquinoline ที่ได้ผลต่อเชื้อมาลาเรียระยะในตับและระยะ gametocyte ประสิทธิผลต่อมาลาเรียได้รับการพิสูจน์แล้ว แต่ในเชิงกลไกยังไม่มีเหตุผลรองรับว่าจะใช้กับ Myiasis ได้

Myiasis เกิดจากตัวอ่อนแมลงวันที่ไชเข้าเนื้อเยื่อ ซึ่งเป็นปรสิตภายนอกชนิดแมลง ต่างจากโปรโตซัวที่ยานี้เคยออกฤทธิ์ จากการวิเคราะห์ที่ประกอบรายงานนี้ ไม่พบกลไกที่เชื่อมการออกฤทธิ์แบบ redox-cycling ของ Primaquine ต่อเชื้อ Plasmodium กับตัวอ่อนแมลงวันได้ คะแนนสูงนี้มาจากโมเดล TxGNN (deep learning) และอาจสะท้อนความคล้ายคลึงระหว่างโรคที่เกี่ยวข้องกันที่โมเดลเรียนรู้มา ไม่ใช่หลักฐานทางชีวภาพ

การคาดการณ์กลุ่ม Myiasis ที่เกี่ยวข้อง (wound myiasis, furuncular myiasis, creeping myiasis) ก็ไม่มีหลักฐานทางคลินิกหรือการทดลองรองรับเช่นกัน

---

## หลักฐานจากการทดลองทางคลินิก

ปัจจุบันยังไม่มีการลงทะเบียนการทดลองทางคลินิกที่เกี่ยวข้อง

---

## หลักฐานจากวรรณกรรม

ปัจจุบันยังไม่มีวรรณกรรมที่เกี่ยวข้อง

<!-- review:begin th-lic-20261031-primaquine-1 -->

> **แก้ไขจากการตรวจสอบ (2026-10-31)**: ข้อความเดิมคือ “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย.” ลบออก: ข้อความไม่ตรงกับข้อมูลทะเบียนตำรับยาในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-10-31) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261031-primaquine-1 -->

<!-- review:begin th-lic-20261106-primaquine-2 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “ทะเบียนนี้ถูกยกเลิกแล้ว ปัจจุบันจึงไม่มีทะเบียนตำรับยาเดี่ยวหรือยาสูตรผสมที่ยังใช้ได้ในประเทศไทย” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-primaquine-2 -->

---

<!-- review:begin th-lt-20261225-primaquine-1 -->

## การทดลองทางคลินิกที่ขึ้นทะเบียนในประเทศไทย

ตารางนี้แสดงการทดลองทางคลินิกแบบมีการแทรกแซง (interventional) ที่ขึ้นทะเบียนใน ClinicalTrials.gov ซึ่งระบุ Primaquine เป็นสิ่งที่ศึกษา และมีสถานที่วิจัยอย่างน้อยหนึ่งแห่งในประเทศไทย ตารางนี้ต่างจากหัวข้อ “หลักฐานจากการทดลองทางคลินิก” ในหน้านี้ ซึ่งกล่าวถึงการทดลองของข้อบ่งใช้ที่โมเดลคาดการณ์ โดยไม่จำกัดประเทศ ส่วนตารางนี้ตอบคำถามว่ายานี้มีการทดลองที่ขึ้นทะเบียนในประเทศไทยหรือไม่ ชื่อการทดลองและชื่อสถานที่วิจัยคัดลอกจากข้อมูลที่ขึ้นทะเบียนไว้ ไม่ได้แปล การขึ้นทะเบียนการทดลองไม่ใช่หลักฐานว่ายาได้ผลกับข้อบ่งใช้นั้น และไม่เปลี่ยนระดับหลักฐานหรือข้อเสนอแนะในหน้านี้

| หมายเลขทะเบียน | ชื่อการทดลอง | ระยะ | สถานะ | จำนวนผู้เข้าร่วม | สถานที่วิจัยในประเทศไทย | ช่วงเวลา |
|------|------|------|------|------|------|------|
| [NCT04704999](https://clinicaltrials.gov/study/NCT04704999) | Southeast Asia Dose Optimization of Tafenoquine | Phase 4 | Recruiting | 820 | Mahidol Vivax Research Unit (MVRU) · Shoklo Malaria Research Unit (SMRU) | 2024-07-22 – 2028-02-07 |
| [NCT03337152](https://clinicaltrials.gov/study/NCT03337152) | Assessing a Risk Model for G6PD Deficiency | Phase 4 | Terminated | 54 | Shoklo Malaria Research Unit (SMRU) | 2018-05-07 – 2018-10-21 |
| [NCT06191458](https://clinicaltrials.gov/study/NCT06191458) | Postpartum Primaquine in Breast Milk | Phase 4 | Completed | 12 | Shoklo Malaria Research Unit (SMRU) | 2024-07-09 – 2025-02-23 |
| [NCT04984759](https://clinicaltrials.gov/study/NCT04984759) | Tafenoquine and Primaquine in Colostrum and Breast Milk | Phase 4 | Withdrawn | 0 | Shoklo Malaria Research Unit (SMRU) | 2023-07-01 – 2025-06-30 |
| [NCT01074905](https://clinicaltrials.gov/study/NCT01074905) | Study on the Treatment of Vivax Malaria | Phase 3 | Completed | 655 | Shoklo Malaria Research Unit | 2010-05 – 2012-10 |
| [NCT02216123](https://clinicaltrials.gov/study/NCT02216123) | Study to Assess the Incidence of Hemolysis, Safety, and Efficacy of Tafenoquine (SB-252263, WR238605) Versus Primaquine in Subjects With Plasmodium Vi… | Phase 3 | Completed | 251 | GSK Investigational Site | 2015-04-30 – 2016-11-04 |
| [NCT01376167](https://clinicaltrials.gov/study/NCT01376167) | Ph 2B/3 Tafenoquine (TFQ) Study in Prevention of Vivax Relapse | Phase 2 | Completed | 851 | GSK Investigational Site | 2014-04-24 – 2016-11-18 |
| [NCT01290601](https://clinicaltrials.gov/study/NCT01290601) | Study to Evaluate the Efficacy and Safety of Tafenoquine for the Treatment of Plasmodium Vivax in Adults | Phase 2 | Terminated | 70 | Bangkok Hospital for Tropical Diseases/Mahidol University | 2003-09-15 – 2005-01-10 |
| [NCT02696954](https://clinicaltrials.gov/study/NCT02696954) | Study of Artemether-lumefantrine, Amodiaquine and Primaquine in Healthy Subjects | Phase 1/2 | Terminated | 17 | Faculty of Tropical Medicine, Mahidol University | 2016-11-18 – 2019-03 |
| [NCT01872702](https://clinicaltrials.gov/study/NCT01872702) | Targeted Chemo-elimination (TCE) of Malaria | N/A | Completed | 8000 | Shoklo Malaria Research Unit | 2013-04 – 2017-07 |
| [NCT01076868](https://clinicaltrials.gov/study/NCT01076868) | Incidence of Vivax Along the Thai Burma Border | N/A | Completed | 403 | Shoklo Malaria Research Unit | 2010-02 – 2014-09-02 |
| [NCT01205178](https://clinicaltrials.gov/study/NCT01205178) | G6PD (Glucose-6-phosphate Dehydrogenase) Study to Evaluate Hemolysis Potential of TFQ (Tafenoquine) | Phase 1 | Completed | 192 | GSK Investigational Site | 2009-07-02 – 2013-04-01 |

แหล่งที่มา: ClinicalTrials.gov (ตัวกรอง AREA[LocationCountry]Thailand AND AREA[StudyType]INTERVENTIONAL) พบ 18 รายการ แสดงในตาราง 12 รายการ เรียงตามระยะการทดลองและจำนวนผู้เข้าร่วม ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lt-20261225-primaquine-1 -->

## ข้อมูลการวางจำหน่ายในประเทศไทย

<!-- licenses:begin -->

| เลขทะเบียน | ผลิตภัณฑ์ | รูปแบบยา | สถานะ |
|------|------|------|------|
| 1A 449/45 | PRIMAQUINE TABLETS 15 MG | FILM - COATED TABLET | คงอยู่ |
| 1A 1637/27 | PRIMAQUIN - BIOLAB TABLETS | SUGAR COATED TABLET | ยกเลิก(28 กุมภาพันธ์ 2537) |
| 1A 297/34 | PRIMA - 7.5 | SUGAR COATED TABLET | ยกเลิก(3 เมษายน 2549) |
| 1A 448/45 | PRIMAQUINE TABLETS 5 MG | FILM - COATED TABLET | ยกเลิก(5 พฤษภาคม 2557) |
| 1A 50/32 | PRIMAQUINE TABLET | SUGAR COATED TABLET | ยกเลิก(23 กรกฎาคม 2562) |
| 1C 357/27 | PRIMAQUINE | SUGAR COATED TABLET | ยกเลิก(28 กุมภาพันธ์ 2537) |

<!-- licenses:end -->

---

<!-- review:begin th-lf-20261225-primaquine-1 -->

## สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย

ตารางนี้สร้างโดยโปรแกรมจากข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) ที่ใช้ในรายงานนี้ ข้อมูลของ Primaquine มีทะเบียนตำรับยา 6 รายการ ยังมีผล 1 รายการ และยกเลิกแล้ว 5 รายการ ตัวเลขในตารางนับเฉพาะทะเบียนที่ยังมีผล ข้อความในคอลัมน์รายการคัดลอกจากต้นฉบับของ อย. ไม่ได้แปล

| หมวด | รายการ (ตามต้นฉบับของ อย.) | จำนวนทะเบียนที่ยังมีผล |
|------|------|------|
| รูปแบบยา | FILM - COATED TABLET | 1 |
| ประเภทยาตามกฎหมาย | ยาอันตราย | 1 |
| ประเภทสูตร | ยาเดี่ยว | 1 |
| ผู้รับอนุญาต | องค์การเภสัชกรรม | 1 |

แหล่งที่มา: ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (pertento) ตามข้อมูลที่ใช้ในรายงานนี้ นับจากทะเบียนที่ยังมีผล 1 รายการ โปรแกรมคำนวณใหม่ทุกครั้งที่ข้อมูลทะเบียนเปลี่ยน ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lf-20261225-primaquine-1 -->

## ข้อพิจารณาด้านความปลอดภัย

- **โรคและภาวะที่ควรระวัง (จากกราฟความรู้ ไม่ใช่ข้อความในเอกสารกำกับยา):** neutropenia, agranulocytosis, ภาวะพร่องเอนไซม์ G6PD, ภาวะโลหิตจางจากเม็ดเลือดแดงแตก (hemolytic anemia), methemoglobinemia จากการขาดเอนไซม์ methemoglobin reductase, glycogen storage disease, cystinuria, galactosemia และการขาดเอนไซม์ pyruvate dehydrogenase E3
- **ปฏิกิริยาระหว่างยา:** พบรายการที่บันทึกไว้ 100 รายการ รายการที่ควรให้ความสำคัญ ได้แก่
  - **ระดับรุนแรง (Major):** Dolasetron
  - **ระดับปานกลาง (Moderate):** Clarithromycin, Levofloxacin, Ondansetron, Granisetron, Palonosetron, Famotidine, Alosetron, Loperamide และยาระบายหลายชนิด (เช่น Bisacodyl, Lactulose, Lactitol, Polyethylene glycol)
  - **ระดับเล็กน้อย (Minor):** Metronidazole

คำเตือนและข้อห้ามใช้จากเอกสารกำกับยาของไทยยังไม่ได้รับการรวบรวม กรุณาดูข้อมูลความปลอดภัยในเอกสารกำกับยา

---

## สรุปและขั้นตอนถัดไป

**การตัดสินใจ: Hold**

**เหตุผล:**
- การคาดการณ์ Myiasis ไม่มีการทดลองทางคลินิก ไม่มีวรรณกรรม และไม่มีกลไกที่สมเหตุสมผลรองรับ
- ยานี้มีความเสี่ยงสำคัญ เช่น เม็ดเลือดแดงแตกในผู้ที่พร่อง G6PD และมีปฏิกิริยาระหว่างยาจำนวนมาก

<!-- review:begin th-lic-20261106-primaquine-3 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “และมีปฏิกิริยาระหว่างยาจำนวนมาก / ทะเบียนยาในไทยถูกยกเลิกแล้ว” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-primaquine-3 -->

**หากต้องการดำเนินการต่อต้อง:**
- ข้อมูลกลไกการออกฤทธิ์ของ Primaquine จากฐานข้อมูลเช่น DrugBank
- การศึกษาก่อนคลินิก (เช่น ทดสอบฤทธิ์ต่อตัวอ่อนแมลงวันในห้องปฏิบัติการ) เพื่อพิสูจน์ว่ามีฤทธิ์จริง
- คำเตือนและข้อห้ามใช้จากเอกสารกำกับยาของ อย. ไทย
- การตรวจสอบสถานะทะเบียนและแหล่งจัดหายา

<!-- review:begin th-lic-20261106-primaquine-4 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “การตรวจสอบสถานะทะเบียนและแหล่งจัดหายา เนื่องจากทะเบียนเดิมถูกยกเลิก” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-primaquine-4 -->

**ข้อสังเกตเพิ่มเติม:** ในรายการที่โมเดลทำนาย **pneumocystosis (ปอดอักเสบจากเชื้อ Pneumocystis)** มีหลักฐานที่ชัดเจนกว่ามาก ได้แก่ การทดลอง Phase 3 ที่เสร็จสิ้นแล้วของสูตร clindamycin ร่วมกับ primaquine ซึ่งใช้เป็นสูตรสำรองเมื่อใช้ TMP-SMX ไม่ได้ หากต้องการหาทิศทางการนำยากลับมาใช้ใหม่ที่มีหลักฐานรองรับ ควรประเมินข้อบ่งใช้นี้เป็นรายงานแยกต่างหาก โดยมีมาตรการกำกับ เช่น การตรวจ G6PD ก่อนใช้ยาและการติดตามภาวะเม็ดเลือดแดงแตกและ methemoglobinemia

<!-- review:begin log -->

## บันทึกการตรวจสอบ

ด้านล่างคือบันทึกการตรวจสอบของหน้านี้ ซึ่งตรวจสอบกับข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) การแก้ไขจำกัดเฉพาะข้อเท็จจริงพื้นฐาน ไม่ได้เขียนการคาดการณ์ของโมเดล ระดับหลักฐาน หรือข้อสรุปใหม่ ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกจากเอกสารกำกับยาทางการหรือฐานข้อมูลที่อ้างถึง (พร้อมคำแปลอย่างไม่เป็นทางการ)

| วันที่ตรวจสอบ | รายการ | การดำเนินการ | แหล่งที่มา |
|------|------|------|------|
| 2026-10-31 | ลบออก: “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “ทะเบียนนี้ถูกยกเลิกแล้ว ปัจจุบันจึงไม่มีทะเบียนตำรับยาเดี่ยวหรือยาสูตรผสมที่ยังใช้ได้ในประเทศไทย” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “ทะเบียนยาในไทยถูกยกเลิกแล้ว” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “เนื่องจากทะเบียนเดิมถูกยกเลิก” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-19 | ข้อความ “ไม่มีข้อมูลกลไกการออกฤทธิ์” ถูกแทนที่ด้วยข้อความจากเอกสารกำกับยาของสหรัฐฯ | ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกพร้อมแหล่งที่มา | [DailyMed: primaquine phosphate prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1bfbf4ae-81b8-4160-a00d-6322aadd4b59) |
| 2026-12-25 | การทดลองที่ขึ้นทะเบียนในประเทศไทย 12 รายการ (คัดจาก ClinicalTrials.gov ตามประเทศของสถานที่วิจัย) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ClinicalTrials.gov](https://clinicaltrials.gov/) |
| 2026-12-25 | สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย (นับจากทะเบียนที่ยังมีผล 1 รายการ) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) |

<!-- review:end log -->

## ข้อจำกัดความรับผิดชอบ

เนื้อหานี้จัดทำขึ้นเพื่อการวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์
จำเป็นต้องมีการตรวจสอบทางคลินิกก่อนนำไปใช้ทางคลินิก

---

