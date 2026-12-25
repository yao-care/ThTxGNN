---
layout: default
title: Ivermectin
parent: เฉพาะการคาดการณ์ (L5)
nav_order: 89
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Ivermectin: ข้อบ่งใช้ใหม่ที่คาดการณ์ Vulvovaginal candidiasis (การติดเชื้อราแคนดิดาในช่องคลอดและบริเวณปากช… (ระดับหลักฐาน L5) ข้อบ่งใช้เดิม: พยาธิ, เหา"
monitor_inn: "Ivermectin"
predicted_indications: ["vulvovaginal candidiasis", "esophageal candidiasis", "anogenital human papillomavirus infection", "vulvovaginitis", "neonatal candidiasis", "congenital candidiasis", "candida glabrata", "postmenopausal atrophic vaginitis", "candidiasis, invasive"]
---

# Ivermectin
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

## Ivermectin: จากพยาธิและเหา สู่ candidiasis ของช่องคลอดและช่องคลอดภายนอก
{: .text-alpha }

## สรุปสั้นๆ

Ivermectin เดิมใช้รักษาโรคพยาธิและเหา โมเดล TxGNN คาดการณ์ว่าอาจมีผลต่อ **candidiasis ของช่องคลอดและช่องคลอดภายนอก (Vulvovaginal Candidiasis)** เป็นอันดับแรก
ขณะนี้ **ยังไม่มีการทดลองทางคลินิกและไม่มีวรรณกรรมที่ตรงกับข้อบ่งใช้นี้** การสนับสนุนมาจากการทำนายของโมเดลเท่านั้น

## ภาพรวมฉบับย่อ

| รายการ | เนื้อหา |
|------|------|
| ข้อบ่งใช้เดิม | พยาธิ, เหา |
| ข้อบ่งใช้ใหม่ที่ทำนาย | Vulvovaginal candidiasis (การติดเชื้อราแคนดิดาในช่องคลอดและบริเวณปากช่องคลอด) |
| คะแนนการทำนาย TxGNN | 0.9995 |
| ระดับหลักฐาน | L5 |
| สถานะการวางจำหน่ายในไทย | วางจำหน่าย (ทะเบียนที่ยังมีผล 5 จาก 6 รายการ) |
| จำนวนทะเบียนตำรับยา | 6 รายการ (ยังมีผล 5) |
| คำแนะนำในการตัดสินใจ | Hold |

## ทำไมการคาดการณ์นี้จึงสมเหตุสมผล?

ตามหัวข้อ “Clinical Pharmacology” ในเอกสารกำกับยาที่ได้รับอนุมัติจาก FDA สหรัฐอเมริกา (Prescribing Information) ของ Ivermectin (คำแปลอย่างไม่เป็นทางการ): “การศึกษาในหลอดทดลองโดยใช้ไมโครโซมจากตับมนุษย์และเอนไซม์ CYP450 ชนิดรีคอมบิแนนท์แสดงให้เห็นว่าไอเวอร์เมกตินถูกเปลี่ยนแปลงโดยหลักผ่านเอนไซม์ CYP3A4” ต้นฉบับภาษาอังกฤษ: "In vitro studies using human liver microsomes and recombinant CYP450 enzymes have shown that ivermectin is primarily metabolized by CYP3A4." ([DailyMed: Stromectol (ivermectin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=681888c9-af79-4b7d-ae80-c3f4f6f1effd) ฉบับวันที่ 2024-09-20 เข้าถึงเมื่อ 2026-11-19) ตามข้อมูลที่ทราบ ivermectin เป็นยาต้านปรสิต ซึ่งออกฤทธิ์โดยจับกับช่องคลอไรด์ที่ควบคุมด้วยกลูตาเมต (glutamate-gated chloride channel) ในสัตว์ไม่มีกระดูกสันหลัง ประสิทธิผลในการรักษาพยาธิและเหาได้รับการยอมรับแล้ว

อย่างไรก็ตาม เชื้อราไม่มีเป้าหมายนี้ จึงยังไม่มีเหตุผลเชิงกลไกที่รองรับฤทธิ์ต้านเชื้อแคนดิดา คะแนนนี้มาจากโมเดล TxGNN (deep learning) และอาจสะท้อนความคล้ายคลึงที่โมเดลเรียนรู้ระหว่างโรคที่เกี่ยวข้องกัน ไม่ใช่หลักฐานทางชีวภาพ ควรตีความอย่างระมัดระวัง

ข้อบ่งใช้อื่นที่โมเดลให้คะแนนสูงก็อยู่ในกลุ่มใกล้เคียงกัน ได้แก่ candidiasis ของหลอดอาหาร (0.9973), การติดเชื้อ HPV บริเวณอวัยวะเพศ (0.9948), ช่องคลอดอักเสบ (0.9936), candidiasis ในทารกแรกเกิด (0.9925), candidiasis แต่กำเนิด (0.9925), Candida glabrata (0.9925), ช่องคลอดอักเสบจากการฝ่อในวัยหมดประจำเดือน (0.9918) และ candidiasis ชนิดลุกลาม (0.9916) ทั้งหมดอยู่ที่ระดับหลักฐาน L5 และคำแนะนำ Hold เช่นกัน

## หลักฐานจากการทดลองทางคลินิก

ปัจจุบันยังไม่มีการลงทะเบียนการทดลองทางคลินิกที่เกี่ยวข้อง

## หลักฐานจากวรรณกรรม

ปัจจุบันยังไม่มีวรรณกรรมที่เกี่ยวข้อง

(หมายเหตุ: มีวรรณกรรมที่ค้นพบ 2 ฉบับภายใต้ข้อบ่งใช้อันดับรองลงมา แต่เป็นรายงานเรื่อง strongyloidiasis และ crusted scabies ซึ่งเป็นคนละโรคกับ candidiasis จึงไม่นับเป็นหลักฐานสนับสนุน)

<!-- review:begin th-lic-20261031-ivermectin-1 -->

> **แก้ไขจากการตรวจสอบ (2026-10-31)**: ข้อความเดิมคือ “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย.” ลบออก: ข้อความไม่ตรงกับข้อมูลทะเบียนตำรับยาในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-10-31) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261031-ivermectin-1 -->

<!-- review:begin th-lt-20261225-ivermectin-1 -->

## การทดลองทางคลินิกที่ขึ้นทะเบียนในประเทศไทย

ตารางนี้แสดงการทดลองทางคลินิกแบบมีการแทรกแซง (interventional) ที่ขึ้นทะเบียนใน ClinicalTrials.gov ซึ่งระบุ Ivermectin เป็นสิ่งที่ศึกษา และมีสถานที่วิจัยอย่างน้อยหนึ่งแห่งในประเทศไทย ตารางนี้ต่างจากหัวข้อ “หลักฐานจากการทดลองทางคลินิก” ในหน้านี้ ซึ่งกล่าวถึงการทดลองของข้อบ่งใช้ที่โมเดลคาดการณ์ โดยไม่จำกัดประเทศ ส่วนตารางนี้ตอบคำถามว่ายานี้มีการทดลองที่ขึ้นทะเบียนในประเทศไทยหรือไม่ ชื่อการทดลองและชื่อสถานที่วิจัยคัดลอกจากข้อมูลที่ขึ้นทะเบียนไว้ ไม่ได้แปล การขึ้นทะเบียนการทดลองไม่ใช่หลักฐานว่ายาได้ผลกับข้อบ่งใช้นั้น และไม่เปลี่ยนระดับหลักฐานหรือข้อเสนอแนะในหน้านี้

| หมายเลขทะเบียน | ชื่อการทดลอง | ระยะ | สถานะ | จำนวนผู้เข้าร่วม | สถานที่วิจัยในประเทศไทย | ช่วงเวลา |
|------|------|------|------|------|------|------|
| [NCT06332872](https://clinicaltrials.gov/study/NCT06332872) | Comparison Effectiveness of Oral Ivermectin , 1% Permethrin Shampoo and 4% Dimeticone Liquid Gel in the Treatment of Pediculosis Capitis Among School… | Phase 4 | Unknown | 117 | Phramongkutklao college of medicine | 2023-12-15 – 2024-05 |
| [NCT04435587](https://clinicaltrials.gov/study/NCT04435587) | Ivermectin vs Combined Hydroxychloroquine and Antiretroviral Drugs (ART) Among Asymptomatic COVID-19 Infection | Phase 4 | Unknown | 80 | Siriraj Hospital · Siriaj Hospital · Sireethorn Nimitvilai และอีก 1 แห่ง | 2020-07-13 – 2021-11 |
| [NCT03690453](https://clinicaltrials.gov/study/NCT03690453) | Effect of Ivermectin Metabolites on Mosquito Survival | Phase 4 | Completed | 20 | Hospital for Tropical Diseases, Faculty of Tropical Medicine, Mahidol University | 2019-02-04 – 2022-04-05 |
| [NCT02045069](https://clinicaltrials.gov/study/NCT02045069) | Efficacy and Safety of Ivermectin Against Dengue Infection | Phase 2/3 | Unknown | 360 | Faculty of Medicine Siriraj Hospital, Mahidol University | 2014-02 – 2016-03 |
| [NCT06259383](https://clinicaltrials.gov/study/NCT06259383) | Oral Ivermectin for Chikungunya Viral Infection | Phase 3 | Completed | 120 | Prince of Songkla University | 2018-01-01 – 2024-01-26 |
| [NCT00765024](https://clinicaltrials.gov/study/NCT00765024) | Ivermectin Versus Albendazole for Chronic Strongyloidiasis | Phase 3 | Completed | 90 | Siriraj Hospital | 2008-07 – 2010-04 |
| [NCT05041907](https://clinicaltrials.gov/study/NCT05041907) | Finding Treatments for COVID-19: A Trial of Antiviral Pharmacodynamics in Early Symptomatic COVID-19 (PLATCOV) | Phase 2 | Recruiting | 3800 | Vajira hospital · Faculty of Tropical Medicine, Mahidol University · Bangplee Hospital | 2021-09-30 – 2027-01 |
| [NCT05155527](https://clinicaltrials.gov/study/NCT05155527) | Ivermectin With Favipiravir in Mild-to-moderate COVID-19 Patients | Phase 2 | Unknown | 200 | JC Kevin Sathorn Bangkok Hotel · Songklanagarind Hospital | 2022-02-10 – 2022-06 |
| [NCT05076253](https://clinicaltrials.gov/study/NCT05076253) | Efficacy of Ivermectin in COVID-19 | Phase 1/2 | Completed | 72 | Thananda Trakarnvanich | 2021-09-01 – 2021-12-01 |
| [NCT03432442](https://clinicaltrials.gov/study/NCT03432442) | Pharmacokinetics and Pharmacodynamics of Ivermectin in Pediatric Dengue Patients | Phase 2 | Completed | 24 | Faculty of Tropical Medicine Siriraj Hospital | 2018-09-04 – 2020-09-22 |
| [NCT06265870](https://clinicaltrials.gov/study/NCT06265870) | Specific Versus Empirical Anthelminthic Treatment in Eosinophilia | N/A | Unknown | 700 | Prince of Songkla University - Hat Yai Campus: Prince of Songkla University | 2024-05-01 – 2025-12-31 |

แหล่งที่มา: ClinicalTrials.gov (ตัวกรอง AREA[LocationCountry]Thailand AND AREA[StudyType]INTERVENTIONAL) พบ 11 รายการ แสดงในตาราง 11 รายการ เรียงตามระยะการทดลองและจำนวนผู้เข้าร่วม ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lt-20261225-ivermectin-1 -->

## ข้อมูลการวางจำหน่ายในประเทศไทย

<!-- licenses:begin -->

| เลขทะเบียน | ผลิตภัณฑ์ | รูปแบบยา | สถานะ |
|------|------|------|------|
| 1A 1/50 (P) | VERMECTIN (6 MG TABLET) | COMPRESSED TABLET | คงอยู่ |
| 1A 1/65 (P) | IVERMED | TABLET | คงอยู่ |
| 1A 1/67 (P) | VERMECTIN INJECTION | SOLUTION FOR INJECTION | คงอยู่ |
| 1A 2/56 (P) | IVER-6 TABLET | FILM - COATED TABLET | คงอยู่ |
| 1A 2/67 (P) | VERMECTIN (18 MG TABLET) | TABLET | คงอยู่ |
| 1A 1/56 (P) | IVER TABLET | COMPRESSED COATING TABLET | ยกเลิก(28 กุมภาพันธ์ 2565) |

<!-- licenses:end -->

<!-- review:begin th-lf-20261225-ivermectin-1 -->

## สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย

ตารางนี้สร้างโดยโปรแกรมจากข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) ที่ใช้ในรายงานนี้ ข้อมูลของ Ivermectin มีทะเบียนตำรับยา 6 รายการ ยังมีผล 5 รายการ และยกเลิกแล้ว 1 รายการ ตัวเลขในตารางนับเฉพาะทะเบียนที่ยังมีผล ข้อความในคอลัมน์รายการคัดลอกจากต้นฉบับของ อย. ไม่ได้แปล

| หมวด | รายการ (ตามต้นฉบับของ อย.) | จำนวนทะเบียนที่ยังมีผล |
|------|------|------|
| รูปแบบยา | TABLET | 2 |
| รูปแบบยา | COMPRESSED TABLET | 1 |
| รูปแบบยา | SOLUTION FOR INJECTION | 1 |
| รูปแบบยา | FILM - COATED TABLET | 1 |
| ประเภทยาตามกฎหมาย | ยาอันตราย | 5 |
| ประเภทสูตร | ยาเดี่ยว | 5 |
| ผู้รับอนุญาต | บริษัท โรงงานเภสัชกรรมแอตแลนติค จำกัด | 3 |
| ผู้รับอนุญาต | บริษัท ที. แมน ฟาร์มา จำกัด | 2 |

แหล่งที่มา: ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (pertento) ตามข้อมูลที่ใช้ในรายงานนี้ นับจากทะเบียนที่ยังมีผล 5 รายการ โปรแกรมคำนวณใหม่ทุกครั้งที่ข้อมูลทะเบียนเปลี่ยน ตรวจสอบเมื่อ 2026-12-25

<!-- review:end th-lf-20261225-ivermectin-1 -->

## ข้อพิจารณาด้านความปลอดภัย

- **โรคที่กราฟความรู้ระบุว่าเป็นข้อห้ามหรือควรระวัง**: โรคโลอาซิส (loiasis) และโรคเท้าช้าง/ฟิลาเรีย (filariasis) (ข้อมูลจากกราฟความรู้ ไม่ใช่ข้อความจากเอกสารกำกับยา)
- **ปฏิกิริยาระหว่างยา**: พบรายการที่ตรวจพบรวม 100 รายการ ระดับปานกลางที่สำคัญ เช่น
  - Warfarin และ Dicoumarol (ยาต้านการแข็งตัวของเลือด)
  - Clarithromycin
  - Aprepitant
  - Cobicistat
  - Deferasirox
  - Fostamatinib
  - Ethanol
  - ไอโอไดด์กัมมันตรังสี (I-123, I-131)
  - Abametapir (ใช้ภายนอก)
  
  รายการอื่น เช่น omeprazole, lansoprazole, prednisone, prednisolone, dexamethasone, ranitidine, famotidine, ursodeoxycholic acid และ heparin ยังไม่ระบุระดับความรุนแรง
- สำหรับคำเตือนและข้อห้ามใช้ตามเอกสารกำกับยา กรุณาดูข้อมูลในเอกสารกำกับยา เนื่องจากข้อมูลจาก อย. ไทยยังไม่ครบ

## สรุปและขั้นตอนถัดไป

**การตัดสินใจ: Hold**

**เหตุผล:**
- มีเพียงคะแนนการทำนายจากโมเดล ไม่มีการทดลองทางคลินิกหรือวรรณกรรมที่ตรงกับโรค และไม่มีกลไกที่รองรับฤทธิ์ต้านเชื้อรา และข้อมูลความปลอดภัยจากเอกสารกำกับยายังไม่ครบ

<!-- review:begin th-lic-20261106-ivermectin-2 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “อีกทั้งใบอนุญาตในไทยถูกยกเลิกแล้ว และข้อมูลความปลอดภัยจากเอกสารกำกับยายังไม่ครบ” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-ivermectin-2 -->

**หากต้องการดำเนินการต่อต้อง:**
- ดึงข้อมูลกลไกการออกฤทธิ์จาก DrugBank
- ดาวน์โหลดและวิเคราะห์เอกสารกำกับยาของ อย. ไทย เพื่อให้ได้คำเตือนและข้อห้ามใช้
- ทดสอบฤทธิ์ต้านเชื้อ Candida ในห้องปฏิบัติการ (in vitro) เพื่อดูว่ามีสัญญาณจริงหรือไม่
- ทบทวนวรรณกรรมที่ตรงกับ vulvovaginal candidiasis โดยเฉพาะ
- ตรวจสอบสถานะการขึ้นทะเบียนและช่องทางการเข้าถึงยาในไทย

<!-- review:begin th-lic-20261106-ivermectin-3 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “ตรวจสอบสถานะการขึ้นทะเบียนและช่องทางการเข้าถึงยาในไทย เนื่องจากใบอนุญาตถูกยกเลิก” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-ivermectin-3 -->

<!-- review:begin log -->

## บันทึกการตรวจสอบ

ด้านล่างคือบันทึกการตรวจสอบของหน้านี้ ซึ่งตรวจสอบกับข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) การแก้ไขจำกัดเฉพาะข้อเท็จจริงพื้นฐาน ไม่ได้เขียนการคาดการณ์ของโมเดล ระดับหลักฐาน หรือข้อสรุปใหม่ ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกจากเอกสารกำกับยาทางการหรือฐานข้อมูลที่อ้างถึง (พร้อมคำแปลอย่างไม่เป็นทางการ)

| วันที่ตรวจสอบ | รายการ | การดำเนินการ | แหล่งที่มา |
|------|------|------|------|
| 2026-10-31 | ลบออก: “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “อีกทั้งใบอนุญาตในไทยถูกยกเลิกแล้ว” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “เนื่องจากใบอนุญาตถูกยกเลิก” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-19 | ข้อความ “ไม่มีข้อมูลกลไกการออกฤทธิ์” ถูกแทนที่ด้วยข้อความจากเอกสารกำกับยาของสหรัฐฯ | ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกพร้อมแหล่งที่มา | [DailyMed: Stromectol (ivermectin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=681888c9-af79-4b7d-ae80-c3f4f6f1effd) |
| 2026-12-25 | การทดลองที่ขึ้นทะเบียนในประเทศไทย 11 รายการ (คัดจาก ClinicalTrials.gov ตามประเทศของสถานที่วิจัย) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ClinicalTrials.gov](https://clinicaltrials.gov/) |
| 2026-12-25 | สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย (นับจากทะเบียนที่ยังมีผล 5 รายการ) | เพิ่มหัวข้อพร้อมแหล่งอ้างอิง | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) |

<!-- review:end log -->

## ข้อจำกัดความรับผิดชอบ

เนื้อหานี้จัดทำขึ้นเพื่อการวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์
จำเป็นต้องมีการตรวจสอบทางคลินิกก่อนนำไปใช้ทางคลินิก

---

