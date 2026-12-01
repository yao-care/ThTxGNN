---
layout: default
title: Montelukast
parent: หลักฐานระดับกลาง (L3-L4)
nav_order: 111
evidence_level: L3
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Montelukast"
predicted_indications: ["bronchitis", "atopic eczema"]
description: "Montelukast: ข้อบ่งใช้ใหม่ที่คาดการณ์ หลอดลมอักเสบ (bronchitis) (ระดับหลักฐาน L3) ทะเบียนตำรับยาในระบบของ อย.: 46 รายการ (ยังมีผล 24)"
---

# Montelukast
{: .fs-9 }

ระดับหลักฐาน: **L3** | ข้อบ่งใช้ที่คาดการณ์: **2** รายการ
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

## Montelukast: หลอดลมอักเสบ (bronchitis)
{: .text-alpha }

## สรุปสั้นๆ

Montelukast เป็นยาในกลุ่มต้านตัวรับ CysLT1 ซึ่งวางจำหน่ายในประเทศไทยอยู่แล้ว โมเดล TxGNN คาดการณ์ว่ายานี้อาจมีผลต่อ **หลอดลมอักเสบ (bronchitis)**

ข้อมูลที่รวบรวมมามีการทดลองทางคลินิก 17 รายการและวรรณกรรม 20 ฉบับ แต่ส่วนใหญ่ศึกษาโรคใกล้เคียง เช่น หลอดลมฝอยอักเสบ (bronchiolitis) และ bronchiolitis obliterans มีเพียง 2 การทดลองที่ศึกษาหลอดลมอักเสบโดยตรง หลักฐานจึงยังจำกัด

## ภาพรวมฉบับย่อ

| รายการ | เนื้อหา |
|------|------|
| ข้อบ่งใช้เดิม | ไม่มีบันทึกในข้อมูลท้องถิ่น |
| ข้อบ่งใช้ใหม่ที่ทำนาย | หลอดลมอักเสบ (bronchitis) |
| คะแนนการทำนาย TxGNN | 0.9995 |
| ระดับหลักฐาน | L3 |
| สถานะการวางจำหน่ายในไทย | วางจำหน่าย (ทะเบียนที่ยังมีผล 24 จาก 46 รายการ) |
| จำนวนทะเบียนตำรับยา | 46 รายการ (ยังมีผล 24) |
| คำแนะนำในการตัดสินใจ | Hold |

## ทำไมการคาดการณ์นี้จึงสมเหตุสมผล?

ตามหัวข้อ “Mechanism of Action” ในเอกสารกำกับยาที่ได้รับอนุมัติจาก FDA สหรัฐอเมริกา (Prescribing Information) ของ Montelukast (คำแปลอย่างไม่เป็นทางการ): “Cysteinyl leukotrienes (LTC 4, LTD 4, LTE 4 ) เป็นผลผลิตจากเมแทบอลิซึมของกรด arachidonic และถูกปล่อยออกมาจากเซลล์หลายชนิด รวมถึง mast cell และ eosinophil สาร eicosanoid เหล่านี้จับกับตัวรับ cysteinyl leukotriene (CysLT) […] Montelukast เป็นสารที่ออกฤทธิ์เมื่อรับประทาน ซึ่งจับกับตัวรับ CysLT 1 ด้วยความชอบจับสูงและมีความจำเพาะสูง (มากกว่าตัวรับอื่นในทางเดินหายใจที่มีความสำคัญทางเภสัชวิทยา เช่น ตัวรับ prostanoid ตัวรับ cholinergic หรือตัวรับ β-adrenergic)” ต้นฉบับภาษาอังกฤษ: "The cysteinyl leukotrienes (LTC 4, LTD 4, LTE 4 ) are products of arachidonic acid metabolism and are released from various cells, including mast cells and eosinophils. These eicosanoids bind to cysteinyl leukotriene (CysLT) receptors. […] Montelukast is an orally active compound that binds with high affinity and selectivity to the CysLT 1 receptor (in preference to other pharmacologically important airway receptors, such as the prostanoid, cholinergic, or β-adrenergic receptor)." ([DailyMed: Singulair (montelukast sodium) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=482dcc92-b47f-4ea6-854a-f5ac2aea7842) ฉบับวันที่ 2025-04-30 เข้าถึงเมื่อ 2026-11-19) แต่ตามความรู้ทางเภสัชวิทยา Montelukast จับกับตัวรับ CysLT1 และลดผลของลิวโคไทรอีนกลุ่มซิสเตอีนิล ผลดังกล่าวได้แก่ หลอดลมหดตัว การหลั่งเมือก และการอักเสบของทางเดินหายใจที่มีเม็ดเลือดขาวอีโอซิโนฟิลเป็นตัวนำ

กลไกเหล่านี้เกี่ยวข้องกับโรคอักเสบของหลอดลม จึงอธิบายได้ว่าทำไมโมเดลจึงให้คะแนนสูงกับหลอดลมอักเสบ มีการศึกษาทั้งในหลอดลมอักเสบชนิดอีโอซิโนฟิลที่ไม่เกี่ยวกับหืด และในหลอดลมฝอยอักเสบจากไวรัสในทารก

ข้อควรระวังคือการทดลองส่วนใหญ่เป็นหลอดลมฝอยอักเสบหรือ bronchiolitis obliterans ซึ่งเป็นคนละโรคกับหลอดลมอักเสบ นอกจากนี้ผลการทบทวนอย่างเป็นระบบเรื่องการป้องกันหายใจมีเสียงวี๊ดหลังหลอดลมฝอยอักเสบก็ยังไม่ชัดเจนว่าเป็นผลบวก

## หลักฐานจากการทดลองทางคลินิก

เรียงจากโรคที่ตรงที่สุดก่อน:

| หมายเลขการทดลอง | ระยะ | สถานะ | จำนวนผู้เข้าร่วม | ผลลัพธ์หลัก |
|---------|------|------|------|---------|
| [NCT04613180](https://clinicaltrials.gov/study/NCT04613180) | Phase 4 | ไม่ทราบ | 100 | ประเมินประสิทธิผลของ montelukast ในการรักษาและป้องกันหลอดลมอักเสบชนิดอุดกั้นที่เป็นซ้ำในเด็กอายุ 1-7 ปี (ตรงกับโรคที่ทำนาย) |
| [NCT01121016](https://clinicaltrials.gov/study/NCT01121016) | Phase 4 | ไม่ทราบ | 63 | RCT แบบปกปิดสองฝ่าย เพิ่ม montelukast ร่วมกับ budesonide พ่นในหลอดลมอักเสบชนิดอีโอซิโนฟิลที่ไม่ใช่หืด โดยวัดอาการไอเป็นหลัก (ตรงกับโรคที่ทำนาย) |
| [NCT00076973](https://clinicaltrials.gov/study/NCT00076973) | Phase 3 | เสร็จสิ้น | 1125 | เปรียบเทียบ MK0476 (montelukast) 2 ขนาดกับยาหลอก ในอาการทางเดินหายใจจากหลอดลมฝอยอักเสบ RSV ในเด็ก 3-24 เดือน |
| [NCT00863317](https://clinicaltrials.gov/study/NCT00863317) | ไม่ระบุ | เสร็จสิ้น | 141 | RCT แบบปกปิดสองฝ่าย ดูผลของ montelukast รายวันต่อระยะเวลาป่วยในทารกที่เป็นหลอดลมฝอยอักเสบครั้งแรก |
| [NCT00524693](https://clinicaltrials.gov/study/NCT00524693) | ไม่ระบุ | เสร็จสิ้น | 51 | RCT แบบปกปิดสองฝ่ายเทียบยาหลอก ใน RSV หลอดลมฝอยอักเสบเฉียบพลัน ดูความก้าวหน้าทางคลินิกและไซโตไคน์ |
| [NCT01370187](https://clinicaltrials.gov/study/NCT01370187) | ไม่ระบุ | เสร็จสิ้น | 146 | montelukast ในหลอดลมฝอยอักเสบเฉียบพลันและอาการหวีดหลังหลอดลมฝอยอักเสบในทารก 3-12 เดือน |
| [NCT00394160](https://clinicaltrials.gov/study/NCT00394160) | Phase 2 | เสร็จสิ้น | 12 | ศึกษาความปลอดภัยเบื้องต้นและระดับยาในพลาสมาของ montelukast แบบเม็ดเกล็ดในเด็กอายุ 1 ถึงน้อยกว่า 3 เดือนที่เป็นหลอดลมฝอยอักเสบ |
| [NCT00394069](https://clinicaltrials.gov/study/NCT00394069) | Phase 2 | เสร็จสิ้น | 14 | ศึกษาความปลอดภัยเบื้องต้นของ montelukast ในเด็กอายุ 3-6 เดือนที่เป็นหลอดลมฝอยอักเสบ |
| [NCT00656058](https://clinicaltrials.gov/study/NCT00656058) | Phase 2 | เสร็จสิ้น | 25 | montelukast ใน bronchiolitis obliterans หลังปลูกถ่ายเซลล์ต้นกำเนิด (โรคใกล้เคียง) |
| [NCT01307462](https://clinicaltrials.gov/study/NCT01307462) | Phase 2 | เสร็จสิ้น | 36 | สูตรผสม fluticasone, azithromycin และ montelukast ใน bronchiolitis obliterans หลังปลูกถ่ายเซลล์ต้นกำเนิด (โรคใกล้เคียง) |

## หลักฐานจากวรรณกรรม

| PMID | ปี | ประเภท | วารสาร | ผลลัพธ์หลัก |
|------|-----|------|------|---------|
| [25563311](https://pubmed.ncbi.nlm.nih.gov/25563311/) | 2015 | การศึกษาทางคลินิก | Chinese Medical Journal | เปรียบเทียบ montelukast ร่วมกับ budesonide กับ budesonide อย่างเดียว ในหลอดลมอักเสบชนิดอีโอซิโนฟิลที่ไม่ใช่หืด โดยดูการอักเสบ อาการไอ และคุณภาพชีวิต |
| [25773054](https://pubmed.ncbi.nlm.nih.gov/25773054/) | 2015 | การทบทวนอย่างเป็นระบบ (Cochrane) | Cochrane Database of Systematic Reviews | ทบทวนยายับยั้งลิวโคไทรอีนในทารกและเด็กเล็กที่เป็นหลอดลมฝอยอักเสบ |
| [24118637](https://pubmed.ncbi.nlm.nih.gov/24118637/) | 2014 | การวิเคราะห์อภิมาน | Pediatric Allergy and Immunology | ทบทวนประสิทธิผลของ montelukast ในการป้องกันอาการหวีดหลังหลอดลมฝอยอักเสบ ซึ่งผลยังไม่ชัดเจนว่าเป็นบวก |
| [29704475](https://pubmed.ncbi.nlm.nih.gov/29704475/) | 2018 | รายงานคณะผู้เชี่ยวชาญ | Chest | ทบทวนการรักษาอาการไอเรื้อรังหลังหลอดลมฝอยอักเสบจากไวรัสในเด็ก |
| [40702225](https://pubmed.ncbi.nlm.nih.gov/40702225/) | 2025 | บทความทบทวน | Lung | กลไกของแมสต์เซลล์ต่ออาการไอไวเกินในหลอดลมอักเสบชนิดอีโอซิโนฟิล |
| [38504551](https://pubmed.ncbi.nlm.nih.gov/38504551/) | 2024 | Review | Therapeutic Advances in Respiratory Disease | ศักยภาพของ montelukast ใน bronchiolitis obliterans syndrome หลังปลูกถ่ายปอดและเซลล์ต้นกำเนิด |
| [14766663](https://pubmed.ncbi.nlm.nih.gov/14766663/) | 2004 | บทความแสดงความเห็น | American Journal of Respiratory and Critical Care Medicine | อภิปรายการใช้ montelukast ในหลอดลมฝอยอักเสบจาก RSV |
| [28545478](https://pubmed.ncbi.nlm.nih.gov/28545478/) | 2017 | การศึกษาในสัตว์ | Journal of Cardiothoracic Surgery | บทบาทของ LTB4 และ montelukast ใน bronchiolitis obliterans ในหนูหลังปลูกถ่ายปอด |

## ข้อมูลการวางจำหน่ายในประเทศไทย

<!-- licenses:begin -->

| เลขทะเบียน | ผลิตภัณฑ์ | รูปแบบยา | สถานะ |
|------|------|------|------|
| 1A 10/63 (NG) | MONTELUKAST GPO | FILM-COATED TABLET | คงอยู่ |
| 1A 13/65 (NG) | ASTAIR | FILM-COATED TABLET | คงอยู่ |
| 1A 15217/65 (NG) | MONKAST-10 | FILM-COATED TABLET | คงอยู่ |
| 1A 15278/65 (NG) | MONKAST-5 | FILM-COATED TABLET | คงอยู่ |
| 1A 17/58 (NG) | MONTULAIR 10 | FILM - COATED TABLET | คงอยู่ |
| 1A 17/67 (NG) | MONLAKAST | FILM-COATED TABLET | คงอยู่ |
| 1A 31/64 (NG) | MONTEK 10 | FILM-COATED TABLET | คงอยู่ |
| 1A 37/60 (NG) | ASTAIR CHEWABLE 5 MG | CHEWABLE TABLET | คงอยู่ |
| 1A 52/65 (NG) | MONTULAIR 4 ORAL GRANULES | GRANULES | คงอยู่ |
| 1A 60/66 (NG) | TOMONT 5 CHEWABLE TABLETS | CHEWABLE TABLET | คงอยู่ |
| 1A 61/66 (NG) | TOMONT | FILM-COATED TABLET | คงอยู่ |
| 1A 703/68 (E) | MONTEKAS | FILM-COATED TABLET | คงอยู่ |
| 1A 9/67 (NG) | MULOZ (5 MG CHEWABLE TABLET) | CHEWABLE TABLET | คงอยู่ |
| 1C 10/66 (NG) | NIKP-MONTELUKAST CHEWABLE TABLET 5 MG | CHEWABLE TABLET | คงอยู่ |
| 1C 14/58 (N) | SINGULAIR (ORAL GRANULES, 4 MG) | GRANULE | คงอยู่ |
| 1C 15/55 (N) | SINGULAIR (4 MG) | CHEWABLE TABLET | คงอยู่ |
| 1C 15074/66 (NG) | MONTEK LOTUS | FILM-COATED TABLET | คงอยู่ |
| 1C 2/64 (NG) | MONTIGET TABLETS 10 MG | FILM-COATED TABLET | คงอยู่ |
| 1C 3/64 (NG) | MONTIGET CHEWABLE TABLETS 5 MG | CHEWABLE TABLET | คงอยู่ |
| 1C 40/60 (NG) | SINGKAST CHEWABLE TABLET 4 MG | CHEWABLE TABLET | คงอยู่ |
| 1C 43/65 (NG) | LUMONT 10 | FILM-COATED TABLET | คงอยู่ |
| 1C 44/55 (N) | SINGULAIR (5 MG) | CHEWABLE TABLET | คงอยู่ |
| 1C 49/62 (NG) | MONTELUKAST SANDOZ | CHEWABLE TABLET | คงอยู่ |
| 1C 51/55 (N) | SINGULAIR (10 MG) | FILM - COATED TABLET | คงอยู่ |
| 1A 10/51 (NG) | MONTEK 10 | FILM - COATED TABLET | ยกเลิก(5 มกราคม 2554) |
| 1A 15008/65 (NG) | MONKAST-10 | FILM-COATED TABLET | ยกเลิก(18 กรกฎาคม 2565) |
| 1A 15123/65 (NG) | MONKAST-5 | FILM-COATED TABLET | ยกเลิก(7 ตุลาคม 2565) |
| 1A 2/54 (NG) | MONTEK 10 | FILM - COATED TABLET | ยกเลิก(17 มิถุนายน 2564) |
| 1A 3/57 (NG) | ASTAIR | FILM - COATED TABLET | ยกเลิก |
| 1C 13/60 (NG) | SINGKAST CHEWABLE TABLET 4 MG | CHEWABLE TABLET | ยกเลิก(21 มิถุนายน 2560) |

ตารางนี้แสดงไม่เกิน 30 รายการ (ทะเบียนที่ยังมีผลก่อน) รายการทั้งหมดดูได้ที่ระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx) ข้อมูลที่ใช้ในรายงานนี้มีทะเบียนตำรับยาทั้งหมด 46 รายการ

<!-- licenses:end -->

สถานะการวางจำหน่าย: วางจำหน่ายแล้ว มีใบอนุญาตทั้งหมด 46 รายการ ที่ยังมีผลบังคับใช้ 24 รายการ และถูกยกเลิก 22 รายการ

<!-- review:begin th-fab-20261112-montelukast-1 -->

> **แก้ไขจากการตรวจสอบ (2026-11-12)**: ข้อความเดิมคือ “ตัวอย่างใบอนุญาตจากข้อมูลที่รวบรวมไว้: / &#124; เลขทะเบียนยา &#124; ชื่อการค้า &#124; รูปแบบยา &#124; สถานะ &#124; / &#124;---------&#124;------&#124;------&#124;------&#124; / &#124; 1A 64/67 &#124; Montelukast &#124; เม็ด &#124; ยกเลิกแล้ว &#124;” ลบออก: ตารางทะเบียนตำรับยาที่เขียนขึ้นตอนสร้างรายงานใหม่ (2026-11-03) ระบุเลขทะเบียน 1A 64/67 ซึ่งไม่ใช่ทะเบียนของยานี้ในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (ข้อมูลวันที่ 2026-11-09) ทะเบียนที่ถูกต้องอยู่ในตารางของหัวข้อนี้ ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อและหัวข้อข้อมูลการวางจำหน่ายในประเทศไทย แหล่งที่มา: [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/)

<!-- review:end th-fab-20261112-montelukast-1 -->

## ข้อพิจารณาด้านความปลอดภัย

**ปฏิกิริยาระหว่างยา**: พบรายงานปฏิกิริยาระหว่างยาทั้งหมด 100 รายการ รายการที่จัดอยู่ในระดับปานกลางมีดังนี้
- Dexamethasone
- Metronidazole
- Miconazole
- Nateglinide
- Nitisinone
- Troglitazone

ยังมียาอื่นอีกหลายตัว เช่น metformin, omeprazole, pantoprazole และ morphine ที่มีรายงานปฏิกิริยาแต่ยังไม่ระบุระดับความรุนแรง

คำเตือนและข้อห้ามใช้ ให้ดูข้อมูลความปลอดภัยในเอกสารกำกับยา

## สรุปและขั้นตอนถัดไป

**การตัดสินใจ: Hold**

**เหตุผล:**
- มีเพียง 2 การทดลองที่ศึกษาหลอดลมอักเสบโดยตรง ทั้งสองเป็น Phase 4 และสถานะไม่ทราบ ส่วนหลักฐานที่เหลือเป็นโรคใกล้เคียง และผลในหลอดลมฝอยอักเสบก็ยังไม่ชัดเจน
- ข้อมูลคำเตือนและข้อห้ามใช้จากเอกสารกำกับยายังไม่ครบ จึงควรตั้งเป็นคำถามวิจัยก่อนตัดสินใจใช้จริง

**หากต้องการดำเนินการต่อต้อง:**
- ตรวจสอบผลและสถานะของ NCT04613180 และ NCT01121016 รวมทั้งวิเคราะห์ผลจากบทความ PMID 25563311 ให้ละเอียด
- ออกแบบหรือหาการทดลองแบบสุ่มที่มีกลุ่มควบคุมในหลอดลมอักเสบ โดยแยกกลุ่มชนิดอีโอซิโนฟิลและชนิดอุดกั้นในเด็กออกจากหลอดลมฝอยอักเสบ
- รวบรวมข้อมูลกลไกการออกฤทธิ์จากฐานข้อมูลยา
- ดึงคำเตือนและข้อห้ามใช้จากเอกสารกำกับยาของไทยมาประเมินความปลอดภัย โดยเฉพาะในเด็กเล็ก

<!-- review:begin log -->

## บันทึกการตรวจสอบ

ด้านล่างคือบันทึกการตรวจสอบของหน้านี้ ซึ่งตรวจสอบกับข้อมูลทะเบียนตำรับยาของสำนักงานคณะกรรมการอาหารและยา (อย.) การแก้ไขจำกัดเฉพาะข้อเท็จจริงพื้นฐาน ไม่ได้เขียนการคาดการณ์ของโมเดล ระดับหลักฐาน หรือข้อสรุปใหม่ ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกจากเอกสารกำกับยาทางการหรือฐานข้อมูลที่อ้างถึง (พร้อมคำแปลอย่างไม่เป็นทางการ)

| วันที่ตรวจสอบ | รายการ | การดำเนินการ | แหล่งที่มา |
|------|------|------|------|
| 2026-10-31 | ลบออก: “ข้อมูลชุดนี้มาจากบัญชียาหลักแห่งชาติ ไม่มีเลขทะเบียนตำรับยาจาก อย” | ไม่มีข้อความนี้แล้วหลังสร้างรายงานใหม่ (2026-11-12: รายงานถูกสร้างใหม่ในเดือนพฤศจิกายน 2026 และไม่มีข้อความนี้แล้ว; เดิม: แก้ไข) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-12 | ลบออก: “1A 64/67” | แก้ไข (แก้ไขเมื่อ 2026-11-24 ฉบับก่อนหน้าเก็บไว้ในบันทึก) | [ระบบค้นหาข้อมูลผลิตภัณฑ์ยา อย. (pertento)](https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx); [สำนักงานคณะกรรมการอาหารและยา (อย.)](https://www.fda.moph.go.th/) |
| 2026-11-19 | ข้อความ “ไม่มีข้อมูลกลไกการออกฤทธิ์” ถูกแทนที่ด้วยข้อความจากเอกสารกำกับยาของสหรัฐฯ | ข้อความว่าไม่มีข้อมูลกลไกการออกฤทธิ์ถูกแทนที่ด้วยข้อความคัดลอกพร้อมแหล่งที่มา | [DailyMed: Singulair (montelukast sodium) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=482dcc92-b47f-4ea6-854a-f5ac2aea7842) |

<!-- review:end log -->

## ข้อจำกัดความรับผิดชอบ

เนื้อหานี้จัดทำขึ้นเพื่อการวิจัยเท่านั้น และไม่ถือเป็นคำแนะนำทางการแพทย์
จำเป็นต้องมีการตรวจสอบทางคลินิกก่อนนำไปใช้ทางคลินิก

---

