---
layout: default
title: Ethambutol
parent: เฉพาะการคาดการณ์ (L5)
nav_order: 67
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Ethambutol: ข้อบ่งใช้ใหม่ที่คาดการณ์ ภาวะฝาปิดกล่องเสียงอักเสบ (Epiglottitis) (ระดับหลักฐาน L5) ข้อบ่งใช้เดิม: วัณโรค"
monitor_inn: "Ethambutol"
predicted_indications: ["epiglottitis", "laryngitis", "meningococcal infection", "peritonitis", "infectious otitis media"]
---

# Ethambutol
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

## Ethambutol: จากวัณโรคสู่ภาวะกล่องเสียงฝาปิดอักเสบ (Epiglottitis)
{: .text-alpha }

## สรุปสั้นๆ

Ethambutol เป็นยาต้านวัณโรคที่ใช้รักษาวัณโรคมาแต่เดิม โมเดล TxGNN คาดการณ์ว่ายานี้อาจมีผลต่อ **ภาวะฝาปิดกล่องเสียงอักเสบ (Epiglottitis)** แต่หลักฐานสนับสนุนยังอ่อนมาก ไม่มีการทดลองทางคลินิกที่ลงทะเบียนไว้ และมี **วรรณกรรมเพียง 1 ฉบับ** ซึ่งเป็นรายงานผู้ป่วยวัณโรคกล่องเสียงที่ได้ยาหลายตัวร่วมกัน

## ภาพรวมฉบับย่อ

| รายการ | เนื้อหา |
|------|------|
| ข้อบ่งใช้เดิม | วัณโรค |
| ข้อบ่งใช้ใหม่ที่ทำนาย | ภาวะฝาปิดกล่องเสียงอักเสบ (Epiglottitis) |
| คะแนนการทำนาย TxGNN | 0.9990 |
| ระดับหลักฐาน | L5 |
| สถานะการวางจำหน่ายในไทย | วางจำหน่าย (ทะเบียนที่ยังมีผล 8 จาก 105 รายการ) |
| จำนวนทะเบียนตำรับยา | 105 รายการ (ยังมีผล 8) |
| คำแนะนำในการตัดสินใจ | Hold |

## ทำไมการคาดการณ์นี้จึงสมเหตุสมผล?

ตามฐานข้อมูล ChEMBL (EMBL-EBI) กลไกการออกฤทธิ์ที่บันทึกไว้ของ Ethambutol (คำแปลอย่างไม่เป็นทางการ): “สารยับยั้งเอนไซม์อะราบิโนซิลทรานสเฟอเรส A” ต้นฉบับภาษาอังกฤษ: "Arabinosyltransferase A inhibitor" ([ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361) CC BY-SA 3.0 เข้าถึงเมื่อ 2026-12-01) ตามข้อมูลที่ทราบ Ethambutol เป็นยาต้านวัณโรคกลุ่มแรก ออกฤทธิ์ยับยั้งเอนไซม์ arabinosyl transferase ซึ่งรบกวนการสร้างผนังเซลล์ของเชื้อมัยโคแบคทีเรีย

ความเชื่อมโยงกับข้อบ่งใช้ใหม่เป็นแบบอ้อม ยานี้อาจเกี่ยวข้องได้เฉพาะกรณีที่ฝาปิดกล่องเสียงอักเสบเกิดจากเชื้อวัณโรค (วัณโรคกล่องเสียง) ไม่ใช่ฤทธิ์ต้านการอักเสบหรือต้านแบคทีเรียทั่วไป วรรณกรรมที่พบรายงานว่าวัณโรคกล่องเสียงมักเกิดที่เส้นเสียงจริงก่อน รองลงมาคือฝาปิดกล่องเสียง และรักษาด้วยยาต้านวัณโรคหลายตัวร่วมกัน (เช่น isoniazid, rifampicin, ethambutol) จึงแยกบทบาทของ ethambutol เองไม่ได้

ดังนั้นคะแนนสูงนี้มาจากโมเดล TxGNN (deep learning) และอาจสะท้อนความคล้ายคลึงที่โมเดลเรียนรู้ระหว่างโรคที่เกี่ยวข้องกัน ไม่ใช่หลักฐานทางชีวภาพ จึงไม่ควรตีความว่ายานี้ใช้รักษาฝาปิดกล่องเสียงอักเสบทั่วไปได้

## หลักฐานจากการทดลองทางคลินิก

ปัจจุบันยังไม่มีการลงทะเบียนการทดลองทางคลินิกที่เกี่ยวข้อง

<!-- review:begin th-lic-20261031-ethambutol-1 -->

> **แก้ไขจากการตรวจสอบ (2026-10-31)**: ข้อความเดิมคือ “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย.” ลบออก: ข้อความไม่ตรงกับข้อมูลทะเบียนตำรับยาในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-10-31) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261031-ethambutol-1 -->

## หลักฐานจากวรรณกรรม

| PMID | ปี | ประเภท | วารสาร | ผลลัพธ์หลัก |
|------|-----|------|------|---------|
| [2806495](https://pubmed.ncbi.nlm.nih.gov/2806495/) | 1989 | Case series | The European Respiratory Journal | ศึกษาผู้ป่วยวัณโรคกล่องเสียง 41 ราย (ปี 1975-1985) ทุกรายมีวัณโรคปอดร่วมหรือเคยเป็นมาก่อน ตำแหน่งที่พบบ่อยรองจากเส้นเสียงจริงคือฝาปิดกล่องเสียง ผู้ป่วยได้รับ isoniazid, rifampicin และ ethambutol ร่วมกัน |

<!-- review:begin th-lt-20261225-ethambutol-1 -->

## การทดลองทางคลินิกที่ขึ้นทะเบียนในประเทศไทย

ตารางนี้แสดงการทดลองทางคลินิกแบบมีการแทรกแซง (interventional) ที่ขึ้นทะเบียนใน ClinicalTrials.gov ซึ่งระบุ Ethambutol เป็นสิ่งที่ศึกษา และมีสถานที่วิจัยอย่างน้อยหนึ่งแห่งในประเทศไทย ตารางนี้ต่างจากหัวข้อ “หลักฐานจากการทดลองทางคลินิก” ในหน้านี้ ซึ่งกล่าวถึงการทดลองของข้อบ่งใช้ที่โมเดลคาดการณ์ โดยไม่จำกัดประเทศ ส่วนตารางนี้ตอบคำถามว่ายานี้มีการทดลองที่ขึ้นทะเบียนในประเทศไทยหรือไม่ ชื่อการทดลองและชื่อสถานที่วิจัยคัดลอกจากข้อมูลที่ขึ้นทะเบียนไว้ ไม่ได้แปล การขึ้นทะเบียนการทดลองไม่ใช่หลักฐานว่ายาได้ผลกับข้อบ่งใช้นั้น และไม่เปลี่ยนระดับหลักฐานหรือข้อเสนอแนะในหน้านี้

| หมายเลขทะเบียน | ชื่อการทดลอง | ระยะ | สถานะ | จำนวนผู้เข้าร่วม | สถานที่วิจัยในประเทศไทย | ช่วงเวลา |
|------|------|------|------|------|------|------|
| [NCT00864383](https://clinicaltrials.gov/study/NCT00864383) | Controlled Comparison of Two Moxifloxacin Containing Treatment Shortening Regimens in Pulmonary Tuberculosis | Phase 3 | Completed | 1931 | Srinagarind Hospital, Division of Pulmonary Medicine, Khon Kaen University · Chest Disease Institute (CDI), Ministry of Public, · Rajavithi Hospital, Division Of Pulmonary Medicine | 2008-01 – 2014-02 |
| [NCT03474198](https://clinicaltrials.gov/study/NCT03474198) | Two-month Regimens Using Novel Combinations to Augment Treatment Effectiveness for Drug-sensitive Tuberculosis | Phase 2/3 | Completed | 675 | King Chulalongkorn Memorial Hospital · Central Chest Institute of Thailand | 2018-03-21 – 2022-01-20 |
| [NCT07595042](https://clinicaltrials.gov/study/NCT07595042) | A Trial of Stratified Patient-Centered Treatment Regimens for Active TB (SPECTRA-TB) | Phase 2 | Not Yet Recruiting | 900 | Thai Red Cross AIDS Research Centre (TRC-ARC) CRS (Site #: 31802) · Siriraj Hospital, Mahidol University NICHD CRS (Site # 5115) · Chiang Mai University HIV Treatment (CMU HIV Treatment) CRS (Site #: 31784) และอีก 1 แห่ง | 2027-06-30 – 2030-10-23 |
| [NCT06192160](https://clinicaltrials.gov/study/NCT06192160) | Trial of Novel Regimens for the Treatment of Pulmonary Tuberculosis | Phase 2 | Suspended | 341 | 5116 Chiangrai Prachanukroh Hospital NICHD CRS · 5115, Siriraj Hospital, Mahidol University NICHD CRS · 31784, Chiang Mai University HIV Treatment (CMU HIV Treatment) CRS และอีก 1 แห่ง | 2025-03-11 – 2028-01-03 |
| [NCT05383742](https://clinicaltrials.gov/study/NCT05383742) | Trial of a Six-Month Regimen of High-Dose Rifampicin, High-Dose Isoniazid, Linezolid, and Pyrazinamide Versus a Standard Nine-Month Regimen for the Tr… | Phase 2 | Recruiting | 330 | Siriraj Hospital, Mahidol University NICHD CRS (Site ID: 5115) · Thai Red Cross AIDS Research Centre (TRC-ARC) CRS (Site ID: 31802) · Chiangrai Prachanukroh Hospital NICHD CRS (Site ID: 5116) | 2023-12-07 – 2030-03-05 |
| [NCT02457208](https://clinicaltrials.gov/study/NCT02457208) | PK Study of Anti-TB Drugs | Phase 1 | Completed | 61 | Shoklo Malaria Research Unit | 2015-07-07 – 2018-01-14 |

แหล่งที่มา: ClinicalTrials.gov (ตัวกรอง AREA[LocationCountry]Thailand AND AREA[StudyType]INTERVENTIONAL) พบ 6 รายการ แสดงในตาราง 6 รายการ เรียงตามระยะการทดลองและจำนวนผู้เข้าร่วม ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lt-20261225-ethambutol-1 -->

## ข้อมูลการวางจำหน่ายในประเทศไทย

<!-- licenses:begin -->

| เลขทะเบียน | ผลิตภัณฑ์ | รูปแบบยา | สถานะ |
|------|------|------|------|
| 1A 1651/28 | LAMBUTOL 500 MG. | FILM - COATED TABLET | คงอยู่ |
| 1A 30/26 | LAMBUTOL | FILM - COATED TABLET | คงอยู่ |
| 1A 349/51 | ETHAM - 500 | FILM - COATED TABLET | คงอยู่ |
| 1A 565/28 | ETHAM-400 | FILM-COATED TABLET | คงอยู่ |
| 1A 661/27 | TOBUTOL TABLETS | TABLET | คงอยู่ |
| 2C 13/65 | FORECOX - TRAC | FILM-COATED TABLET | คงอยู่ |
| 2C 6/67 | RIFAMPIN, ISONIAZID, PYRAZINAMIDE AND ETHAMBUTOL HYDROCHLORI | FILM-COATED TABLET | คงอยู่ |
| 2C 7/67 | RIFAMPIN, ISONIAZID AND ETHAMBUTOL HYDROCHLORIDE TABLET | FILM-COATED TABLET | คงอยู่ |
| 1A 1/27 | E.T.B. TABLETS (FILM COATED TABLETS) | FILM - COATED TABLET | ยกเลิก(15 ธันวาคม 2559) |
| 1A 1000/28 | C.BUTOL (500 MG.) | FILM - COATED TABLET | ยกเลิก(1 มกราคม 2522) |
| 1A 1013/31 | TUBERTAN 400 | COMPRESSED TABLET | ยกเลิก(28 กุมภาพันธ์ 2537) |
| 1A 1016/29 | AMBUTOL | FILM - COATED TABLET | ยกเลิก |
| 1A 102/26 | C.BUTOL 400 MG | FILM - COATED TABLET | ยกเลิก(1 มกราคม 2522) |
| 1A 1023/27 | EBUTAL TABLETS | FILM - COATED TABLET | ยกเลิก(27 กุมภาพันธ์ 2541) |
| 1A 1034/30 | TUBERTHAM 400 TABLETS | FILM - COATED TABLET | ยกเลิก(29 กุมภาพันธ์ 2551) |
| 1A 108/28 | MOBUTOL-250 | FILM - COATED TABLET | ยกเลิก(3 พฤษภาคม 2548) |
| 1A 1120/30 | ASIABUTAL FILM COATED TABLETS | FILM - COATED TABLET | ยกเลิก(27 กุมภาพันธ์ 2541) |
| 1A 1151/27 | BUTOLAM TABLETS | FILM - COATED TABLET | ยกเลิก(5 เมษายน 2545) |
| 1A 1171/27 | TIBITOL | FILM - COATED TABLET | ยกเลิก(5 เมษายน 2545) |
| 1A 1180/28 | DEBUTOL 400 MG | FILM - COATED TABLET | ยกเลิก(1 มกราคม 2522) |
| 1A 1181/28 | DEBUTOL 500 MG | FILM - COATED TABLET | ยกเลิก(1 มกราคม 2522) |
| 1A 119/28 | ETIBI 500 MG. | FILM - COATED TABLET | ยกเลิก(28 กุมภาพันธ์ 2537) |
| 1A 1207/30 | TEBEUTOL-400 | FILM - COATED TABLET | ยกเลิก(28 กุมภาพันธ์ 2537) |
| 1A 1215/41 | SERVAMBUTOL 400 | FILM - COATED TABLET | ยกเลิก(31 พฤษภาคม 2555) |
| 1A 1288/27 | TIBITOL | FILM - COATED TABLET | ยกเลิก(5 เมษายน 2545) |
| 1A 1373/28 | DEBUTOL 250 MG. | FILM - COATED TABLET | ยกเลิก(1 มกราคม 2522) |
| 1A 1428/27 | BUTOLAM TABLETS | FILM - COATED TABLET | ยกเลิก(5 เมษายน 2545) |
| 1A 1460/27 | E.T.B. TABLETS (FILM COATED TABLETS) | FILM - COATED TABLET | ยกเลิก(15 ธันวาคม 2559) |
| 1A 1494/27 | CONBUTOL | FILM - COATED TABLET | ยกเลิก(3 เมษายน 2549) |
| 1A 1539/28 | A.T.B.(ETHAMBUTOL 500 MG. TABLETS) | FILM - COATED TABLET | ยกเลิก |

ตารางนี้แสดงไม่เกิน 30 รายการ (ทะเบียนที่ยังมีผลก่อน) รายการทั้งหมดดูได้ที่ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) ข้อมูลที่ใช้ในรายงานนี้มีทะเบียนตำรับยาทั้งหมด 105 รายการ

<!-- licenses:end -->

<!-- review:begin th-lic-20261106-ethambutol-2 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “ใบอนุญาตนี้มีสถานะ **ยกเลิกแล้ว**” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-ethambutol-2 -->

<!-- review:begin th-lf-20261225-ethambutol-1 -->

## สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย

ตารางนี้สร้างโดยโปรแกรมจากข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) ที่ใช้ในรายงานนี้ ข้อมูลของ Ethambutol มีทะเบียนตำรับยา 105 รายการ ยังมีผล 8 รายการ และยกเลิกแล้ว 97 รายการ ตัวเลขในตารางนับเฉพาะทะเบียนที่ยังมีผล ข้อความในคอลัมน์รายการคัดลอกจากต้นฉบับของ อย. ไม่ได้แปล

| หมวด | รายการ (ตามต้นฉบับของ อย.) | จำนวนทะเบียนที่ยังมีผล |
|------|------|------|
| รูปแบบยา | FILM-COATED TABLET | 4 |
| รูปแบบยา | FILM - COATED TABLET | 3 |
| รูปแบบยา | TABLET | 1 |
| ประเภทยาตามกฎหมาย | ยาควบคุมพิเศษ | 7 |
| ประเภทยาตามกฎหมาย | ยาอันตราย | 1 |
| ประเภทสูตร | ยาเดี่ยว | 5 |
| ประเภทสูตร | สูตรผสม | 3 |
| ผู้รับอนุญาต | บริษัท โรงงานเภสัชกรรมแอตแลนติค จำกัด | 2 |
| ผู้รับอนุญาต | บริษัท พอนด์ เคมีคอล จำกัด | 2 |
| ผู้รับอนุญาต | บริษัท อินฟินิตี้ ฟาร์มาซูติคอล จำกัด | 2 |
| ผู้รับอนุญาต | บริษัท เยนเนอร์ราลดรั๊กส์เฮ้าส์ จำกัด | 1 |
| ผู้รับอนุญาต | บริษัท แอตแลนต้า เมดดิคแคร์ จำกัด | 1 |

แหล่งที่มา: ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (pertento) ตามข้อมูลที่ใช้ในรายงานนี้ นับจากทะเบียนที่ยังมีผล 8 รายการ โปรแกรมคำนวณใหม่ทุกครั้งที่ข้อมูลทะเบียนเปลี่ยน ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lf-20261225-ethambutol-1 -->

## ข้อพิจารณาด้านความปลอดภัย

ข้อมูลคำเตือนและข้อห้ามใช้จากเอกสารกำกับยาไทยยังไม่ครบถ้วน กรุณาดูข้อมูลในเอกสารกำกับยา

- **โรคที่มีความเสี่ยงตามกราฟความรู้ (ไม่ใช่ข้อความจากฉลากยา):** โรคไต, หนองในท่อไต (pyoureter), เกาต์, จอประสาทตาเสื่อมจากเบาหวาน, ต้อกระจกจากเบาหวาน และเส้นประสาทตาอักเสบ ควรใช้ความระมัดระวังเป็นพิเศษในผู้ป่วยกลุ่มนี้ โดยเฉพาะความเสี่ยงต่อระบบประสาทตา
- **ปฏิกิริยาระหว่างยา:** พบข้อมูลปฏิกิริยาระหว่างยา 100 รายการ ระดับปานกลางที่ควรระวัง ได้แก่ metronidazole, picosulfuric acid, naltrexone, rosuvastatin, simvastatin, tinidazole และ aluminum hydroxide ส่วนยาอื่น เช่น omeprazole, pantoprazole, prednisone และ morphine ยังไม่ระบุระดับความรุนแรง

## สรุปและขั้นตอนถัดไป

**การตัดสินใจ: Hold**

**เหตุผล:**
- หลักฐานมีเพียงรายงานผู้ป่วยที่ใช้ยาหลายตัวร่วมกันในวัณโรคกล่องเสียง ไม่มีการทดลองทางคลินิก และไม่สามารถแยกผลของ ethambutol ได้

<!-- review:begin th-lic-20261106-ethambutol-3 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “ethambutol ได้ นอกจากนี้ใบอนุญาตในไทยถูกยกเลิกทั้งหมดแล้ว” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-ethambutol-3 -->

**หากต้องการดำเนินการต่อต้อง:**
- ข้อมูลกลไกการออกฤทธิ์โดยละเอียดจาก DrugBank
- ข้อมูลคำเตือนและข้อห้ามใช้จากเอกสารกำกับยาของ อย. ไทย
- หลักฐานที่ชัดเจนว่าฝาปิดกล่องเสียงอักเสบที่เป็นเป้าหมายมีสาเหตุจากเชื้อมัยโคแบคทีเรีย (ไม่ใช่ภาวะนี้ทั่วไป)
- การทบทวนวรรณกรรมเพิ่มเติม และพิจารณาสถานะทะเบียนยาใหม่หากจะนำกลับมาใช้ในประเทศ

<!-- review:begin log -->

## บันทึกการตรวจสอบ

ด้านล่างคือบันทึกการตรวจสอบของหน้านี้ ซึ่งตรวจสอบกับข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) การแก้ไขจำกัดเฉพาะข้อเท็จจริงพื้นฐาน ไม่ได้เขียนการคาดการณ์ของโมเดล ระดับหลักฐาน หรือข้อสรุปใหม่ ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกจากเอกสารกำกับยาทางการหรือฐานข้อมูลที่อ้างถึง (พร้อมคำแปลอย่างไม่เป็นทางการ)

| วันที่ตรวจสอบ | รายการ | การดำเนินการ | แหล่งที่มา |
|------|------|------|------|
| 2026-10-31 | ลบออก: “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “ใบอนุญาตนี้มีสถานะ **ยกเลิกแล้ว**” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “นอกจากนี้ใบอนุญาตในไทยถูกยกเลิกทั้งหมดแล้ว” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-12-01 | ข้อความ “ไม่มีข้อมูลกลไกการออกฤทธิ์” ถูกแทนที่ด้วยข้อความจากฐานข้อมูล ChEMBL | ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกพร้อมแหล่งที่มา | [ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361) |
| 2026-12-25 | การทดลองที่ขึ้นทะเบียนในประเทศไทย 6 รายการ (คัดจาก ClinicalTrials.gov ตามประเทศของสถานที่วิจัย) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ClinicalTrials.gov](https://clinicaltrials.gov/) |
| 2026-12-25 | สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย (นับจากทะเบียนที่ยังมีผล 8 รายการ) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) |

<!-- review:end log -->

## ข้อจำกัดความรับผิดชอบ

เนื้อหานี้จัดทำขึ้นเพื่อการวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์
จำเป็นต้องมีการตรวจสอบทางคลินิกก่อนนำไปใช้ทางคลินิก

---

