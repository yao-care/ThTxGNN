---
layout: default
title: Prednisolone
parent: หลักฐานระดับสูง (L1-L2)
nav_order: 128
evidence_level: L2
indication_count: 9
last_modified_at: 2026-11-24
description: "Prednisolone: ข้อบ่งใช้ใหม่ที่คาดการณ์ โรคผมร่วงเป็นหย่อม (Alopecia Areata) (ระดับหลักฐาน L2) ข้อบ่งใช้เดิม: ต้านการอักเสบ, ภูมิแพ้รุนแรง"
monitor_inn: "Prednisolone"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia antibody deficiency", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "prolapse of lacrimal gland"]
---

# Prednisolone
{: .fs-9 }

ระดับหลักฐาน: **L2** | ข้อบ่งใช้ที่คาดการณ์: **9** รายการ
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

## Prednisolone: จากการต้านการอักเสบและภูมิแพ้รุนแรงสู่โรคผมร่วงเป็นหย่อม (Alopecia Areata)
{: .text-alpha }

## สรุปสั้นๆ

Prednisolone เป็นยากลุ่มกลูโคคอร์ติคอยด์ ซึ่งเดิมใช้ต้านการอักเสบและรักษาอาการภูมิแพ้รุนแรง
โมเดล TxGNN คาดการณ์ว่าอาจมีผลต่อ **โรคผมร่วงเป็นหย่อม (Alopecia Areata)**
ปัจจุบันยังไม่มีการทดลองทางคลินิกที่ลงทะเบียนไว้ แต่มี **วรรณกรรม 20 ฉบับ** สนับสนุน รวมถึง RCT แบบมีกลุ่มควบคุมด้วยยาหลอก 1 ฉบับ และการทบทวนอย่างเป็นระบบหลายฉบับ

## ภาพรวมฉบับย่อ

| รายการ | เนื้อหา |
|------|------|
| ข้อบ่งใช้เดิม | ต้านการอักเสบ, ภูมิแพ้รุนแรง |
| ข้อบ่งใช้ใหม่ที่ทำนาย | โรคผมร่วงเป็นหย่อม (Alopecia Areata) |
| คะแนนการทำนาย TxGNN | 0.9999 |
| ระดับหลักฐาน | L2 |
| สถานะการวางจำหน่ายในไทย | วางจำหน่าย (ทะเบียนที่ยังมีผล 76 จาก 379 รายการ) |
| จำนวนทะเบียนตำรับยา | 379 รายการ (ยังมีผล 76) |
| คำแนะนำในการตัดสินใจ | Proceed with Guardrails |

## ทำไมการคาดการณ์นี้จึงสมเหตุสมผล?

ตามหัวข้อ “Mechanism of Action” ในเอกสารกำกับยาที่ได้รับอนุมัติจาก FDA สหรัฐอเมริกา (Prescribing Information) ของ Prednisolone (คำแปลอย่างไม่เป็นทางการ): “Prednisolone เป็นยาสเตียรอยด์ของต่อมหมวกไตส่วนนอกชนิดสังเคราะห์ซึ่งมีฤทธิ์แบบกลูโคคอร์ติคอยด์เป็นหลัก ฤทธิ์บางประการเหล่านี้เลียนแบบการออกฤทธิ์ทางสรีรวิทยาของกลูโคคอร์ติโคสเตียรอยด์ที่ร่างกายสร้างขึ้นเอง แต่ฤทธิ์อื่น ๆ ไม่จำเป็นต้องสะท้อนถึงหน้าที่ปกติใด ๆ ของฮอร์โมนต่อมหมวกไต โดยจะพบได้เฉพาะหลังจากการให้ยาในขนาดรักษาที่สูงเท่านั้น” ต้นฉบับภาษาอังกฤษ: "Prednisolone is a synthetic adrenocortical steroid drug with predominantly glucocorticoid properties. Some of these properties reproduce the physiological actions of endogenous glucocorticosteroids, but others do not necessarily reflect any of the adrenal hormones' normal functions; they are seen only after administration of large therapeutic doses of the drug." ([DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1) ฉบับวันที่ 2025-06-03 เข้าถึงเมื่อ 2026-11-19) แต่ตามความรู้ทั่วไป Prednisolone เป็นกลูโคคอร์ติคอยด์ที่มีฤทธิ์กดภูมิคุ้มกันและต้านการอักเสบในวงกว้าง

โรคผมร่วงเป็นหย่อมเป็นโรคภูมิต้านตนเองที่เซลล์ T เข้าทำลายรูขุมขน ฤทธิ์กดภูมิคุ้มกันของยาจึงอาจลดการโจมตีนี้ได้ มีงานวิจัยแบบ RCT ที่ใช้ยาหลอกเป็นกลุ่มควบคุมในการให้ prednisolone แบบพัลส์ และการทบทวนอย่างเป็นระบบหลายฉบับที่แสดงประโยชน์ระยะสั้น

อย่างไรก็ตาม โรคมักกลับเป็นซ้ำเมื่อหยุดยา และผลข้างเคียงของสเตียรอยด์จำกัดการใช้ระยะยาว

## หลักฐานจากการทดลองทางคลินิก

ปัจจุบันยังไม่มีการลงทะเบียนการทดลองทางคลินิกที่เกี่ยวข้อง

<!-- review:begin th-lic-20261031-prednisolone-1 -->

> **แก้ไขจากการตรวจสอบ (2026-10-31)**: ข้อความเดิมคือ “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย.” ลบออก: ข้อความไม่ตรงกับข้อมูลทะเบียนตำรับยาในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-10-31) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261031-prednisolone-1 -->

## หลักฐานจากวรรณกรรม

| PMID | ปี | ประเภท | วารสาร | ผลลัพธ์หลัก |
|------|-----|------|------|---------|
| [15692475](https://pubmed.ncbi.nlm.nih.gov/15692475/) | 2005 | RCT | J Am Acad Dermatol | การให้ prednisolone แบบพัลส์ทางปากเทียบกับยาหลอกในผมร่วงเป็นหย่อม เป็นการศึกษาแรกที่มีกลุ่มควบคุมด้วยยาหลอก |
| [37870096](https://pubmed.ncbi.nlm.nih.gov/37870096/) | 2023 | Meta-analysis | Cochrane Database Syst Rev | วิเคราะห์เครือข่ายการรักษาผมร่วงเป็นหย่อม เช่น ยากดภูมิคุ้มกัน ยากระตุ้นการงอกของผม และภูมิคุ้มกันบำบัดแบบสัมผัส |
| [30191561](https://pubmed.ncbi.nlm.nih.gov/30191561/) | 2019 | Meta-analysis | Australas J Dermatol | ทบทวนอย่างเป็นระบบถึงหลักฐานของการรักษาแบบระบบในผมร่วงเป็นหย่อม |
| [37992355](https://pubmed.ncbi.nlm.nih.gov/37992355/) | 2023 | Review | Dermatol Pract Concept | ทบทวนประสิทธิผล อัตราการกลับเป็นซ้ำ และผลข้างเคียงของคอร์ติโคสเตียรอยด์แบบพัลส์ |
| [36461625](https://pubmed.ncbi.nlm.nih.gov/36461625/) | 2023 | Review | Pediatr Dermatol | ทบทวนขนาดยาและการให้คอร์ติโคสเตียรอยด์แบบพัลส์ในเด็ก |
| [21572877](https://pubmed.ncbi.nlm.nih.gov/21572877/) | 2009 | Cohort | Dermato-endocrinology | Prednisolone พัลส์ขนาดปานกลางได้ผลในระยะเริ่มต้น แต่ผลข้างเคียงทำให้บางรายต้องหยุดยา |
| [28140540](https://pubmed.ncbi.nlm.nih.gov/28140540/) | 2017 | Cohort | J Dtsch Dermatol Ges | ให้สเตียรอยด์ขนาดสูงตามด้วยขนาดต่ำในเด็กที่เป็นรุนแรง เพื่อคงผลการรักษา |

## ข้อมูลการวางจำหน่ายในประเทศไทย

<!-- licenses:begin -->

| เลขทะเบียน | ผลิตภัณฑ์ | รูปแบบยา | สถานะ |
|------|------|------|------|
| 1A 1143/43 | PREDNISOLONE | COMPRESSED TABLET | คงอยู่ |
| 1A 1144/43 | PREDNISOLONE | COMPRESSED TABLET | คงอยู่ |
| 1A 138/30 | PREDNISOLONE TABLETS | TABLET | คงอยู่ |
| 1A 143/44 | PREDNISOLONE TABLETS | COMPRESSED TABLET | คงอยู่ |
| 1A 1438/27 | FORTISONE | TABLET | คงอยู่ |
| 1A 147/28 | PREDNISOLONE 5 MG. | TABLET | คงอยู่ |
| 1A 162/61 | PREDSIRUP 5 | SYRUP | คงอยู่ |
| 1A 165/55 | PREDNISOLONE TABLETS | COMPRESSED TABLET | คงอยู่ |
| 1A 1918/29 | PREDNISOLONE TABLETS | COMPRESSED TABLET | คงอยู่ |
| 1A 1965/28 | PRESOGA | TABLET | คงอยู่ |
| 1A 1973/28 | PREDNERSONE CAPSULES | CAPSULE, HARD | คงอยู่ |
| 1A 1995/30 | PREDSOMED | TABLET | คงอยู่ |
| 1A 2051/29 | PREDNISOLONE TABLETS | TABLET | คงอยู่ |
| 1A 2116/28 | MINISOLONE | TABLET | คงอยู่ |
| 1A 2124/30 | INF-OPH (EYE DROPS) | EYE DROPS, SUSPENSION | คงอยู่ |
| 1A 215/29 | PREDNISOLONE | COMPRESSED TABLET | คงอยู่ |
| 1A 225/31 | PREDNISOLONE TABLETS | COATED TABLET | คงอยู่ |
| 1A 234/56 | NISOLONE (Y) TABLETS | COMPRESSED TABLET | คงอยู่ |
| 1A 238/55 | PREDCORTIN | COMPRESSED TABLET | คงอยู่ |
| 1A 256/53 | PREDNISOLONE | COMPRESSED TABLET | คงอยู่ |
| 1A 2619/29 | PREDNISOLONE TABLETS | TABLET | คงอยู่ |
| 1A 271/44 | PREDNISOLONE TABLETS | COMPRESSED TABLET | คงอยู่ |
| 1A 272/44 | PREDNISOLONE TABLETS | COMPRESSED TABLET | คงอยู่ |
| 1A 273/44 | PREDNISOLONE TABLETS | COMPRESSED TABLET | คงอยู่ |
| 1A 274/44 | PREDNISOLONE TABLETS | COMPRESSED TABLET | คงอยู่ |
| 1A 274/61 | PREDMAN FILM COATED TABLET | FILM - COATED TABLET | คงอยู่ |
| 1A 275/44 | PREDNISOLONE TABLETS | COMPRESSED TABLET | คงอยู่ |
| 1A 276/44 | PREDNISOLONE TABLETS | COMPRESSED TABLET | คงอยู่ |
| 1A 281/55 | MEDSOLONE TABLETS | COMPRESSED TABLET | คงอยู่ |
| 1A 30/67 (E) | PREDNISOLONE TABLETS | TABLET | คงอยู่ |

ตารางนี้แสดงไม่เกิน 30 รายการ (ทะเบียนที่ยังมีผลก่อน) รายการทั้งหมดดูได้ที่ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) ข้อมูลที่ใช้ในรายงานนี้มีทะเบียนตำรับยาทั้งหมด 379 รายการ

<!-- licenses:end -->

## ข้อพิจารณาด้านความปลอดภัย

- **โรคที่มีความเสี่ยงตามฐานความรู้ TxGNN (ไม่ใช่ข้อความจากเอกสารกำกับยา)**: ความดันโลหิตสูง, ภาวะน้ำตาลในเลือดสูง, หัวใจล้มเหลวแบบคั่ง, โรคลมชัก, โรคพอร์ฟิเรีย, ภาวะต่อมใต้สมองทำงานบกพร่อง, โรคหัด และกระจกตาอักเสบจากเชื้อเริม
- **ปฏิกิริยาระหว่างยา**: พบข้อมูลปฏิกิริยาระหว่างยา 100 รายการ ที่สำคัญคือระดับรุนแรง (Major) กับ Adalimumab ส่วนระดับปานกลางที่พบ เช่น ยากลุ่ม NSAIDs (Ibuprofen, Ketorolac), Nifedipine, Ethinylestradiol, Isotretinoin, Acarbose, Acetazolamide, Aliskiren, Alemtuzumab และวัคซีนบาดทะยัก
- ข้อมูลคำเตือนและข้อห้ามใช้จากเอกสารกำกับยาของไทยยังไม่ครบถ้วน กรุณาดูข้อมูลความปลอดภัยในเอกสารกำกับยา

## ข้อบ่งใช้ใหม่อื่นที่โมเดลทำนาย (หลักฐานอ่อนกว่า)

| โรค | คะแนน TxGNN | ระดับหลักฐาน | คำแนะนำ | หมายเหตุ |
|------|------|------|------|------|
| Alopecia mucinosa | 0.9999 | L5 | Hold | มีเพียงรายงานการใช้ cyclosporine ไม่ใช่ prednisolone |
| Folliculitis decalvans | 0.9998 | L5 | Hold | รายงานการใช้ยาหลายตัวร่วมกัน แยกผลของ prednisolone ไม่ได้ |
| Telogen effluvium และโรคอื่นอีก 5 โรค | 99.93–0.9998 | L5 | Hold | อาศัยการทำนายของโมเดลเท่านั้น ไม่มีกลไกรองรับชัดเจน |

## สรุปและขั้นตอนถัดไป

**การตัดสินใจ: Proceed with Guardrails**

**เหตุผล:**
- มี RCT แบบมียาหลอกควบคุมและการทบทวนอย่างเป็นระบบที่สนับสนุนประโยชน์ระยะสั้นในผมร่วงเป็นหย่อม แต่ยังไม่มีการทดลองทางคลินิกที่ลงทะเบียนไว้ และโรคมักกลับเป็นซ้ำพร้อมผลข้างเคียงจากสเตียรอยด์

<!-- review:begin th-lic-20261106-prednisolone-2 -->

> **แก้ไขจากการตรวจสอบ (2026-11-06)**: ข้อความเดิมคือ “และโรคมักกลับเป็นซ้ำพร้อมผลข้างเคียงจากสเตียรอยด์ / ใบอนุญาตในไทยถูกยกเลิกทั้งหมด จึงต้องมีทะเบียนที่ใช้ได้ก่อนนำไปใช้จริง” ลบออก: ข้อความว่าทะเบียนตำรับยาถูกยกเลิกทั้งหมดหรือไม่มีทะเบียนที่ยังมีผล ไม่ตรงกับข้อมูลในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (2026-11-06) ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-lic-20261106-prednisolone-2 -->

**หากต้องการดำเนินการต่อต้อง:**
- ดาวน์โหลดและวิเคราะห์เอกสารกำกับยาจาก อย. ไทย เพื่อให้ได้คำเตือนและข้อห้ามใช้ (เป็นข้อมูลที่ขาดและมีผลต่อการคัดกรองความปลอดภัย)
- ข้อมูลกลไกการออกฤทธิ์โดยละเอียดจาก DrugBank
- ตรวจสอบสถานะทะเบียนยาหรือยื่นขึ้นทะเบียนใหม่
- กำหนดแผนขนาดยาพัลส์ การติดตามผลข้างเคียง และแผนรับมือการกลับเป็นซ้ำ
- ระวังผู้ป่วยที่มีโรคความดันโลหิตสูง เบาหวาน หรือหัวใจล้มเหลว และตรวจสอบยาที่ใช้ร่วม โดยเฉพาะ Adalimumab

<!-- review:begin log -->

## บันทึกการตรวจสอบ

ด้านล่างคือบันทึกการตรวจสอบของหน้านี้ ซึ่งตรวจสอบกับข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) การแก้ไขจำกัดเฉพาะข้อเท็จจริงพื้นฐาน ไม่ได้เขียนการคาดการณ์ของโมเดล ระดับหลักฐาน หรือข้อสรุปใหม่ ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกจากเอกสารกำกับยาทางการหรือฐานข้อมูลที่อ้างถึง (พร้อมคำแปลอย่างไม่เป็นทางการ)

| วันที่ตรวจสอบ | รายการ | การดำเนินการ | แหล่งที่มา |
|------|------|------|------|
| 2026-10-31 | ลบออก: “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-06 | ลบออก: “ใบอนุญาตในไทยถูกยกเลิกทั้งหมด จึงต้องมีทะเบียนที่ใช้ได้ก่อนนำไปใช้จริง” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-19 | ข้อความ “ไม่มีข้อมูลกลไกการออกฤทธิ์” ถูกแทนที่ด้วยข้อความจากเอกสารกำกับยาของสหรัฐฯ | ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกพร้อมแหล่งที่มา | [DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1) |

<!-- review:end log -->

## ข้อจำกัดความรับผิดชอบ

เนื้อหานี้จัดทำขึ้นเพื่อการวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์
จำเป็นต้องมีการตรวจสอบทางคลินิกก่อนนำไปใช้ทางคลินิก

---

