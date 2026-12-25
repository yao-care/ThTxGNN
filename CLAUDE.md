# TxGNN 國際化 SOP - 從初始化包建立地區藥品老藥新用預測系統

## 目標

將此初始化包轉換為您國家的藥品老藥新用預測系統。

**使用方式**：
1. 解壓縮 TxGNN_init.zip
2. 閱讀本文件，按照階段化流程執行
3. 將 `.template` 檔案改名並填入當地資訊
4. 執行預測流程

---

## 一、元件分類總覽

### 1.1 通用元件（直接使用，約 60-70%）

| 類別 | 檔案 | 說明 |
|------|------|------|
| **TxGNN 知識圖譜** | `data/node.csv`, `data/kg.csv` | 知識圖譜基礎資料（需下載） |
| **詞彙表提取** | `scripts/prepare_external_data.py` | 從 TxGNN 提取 DrugBank/疾病詞彙 |
| **藥名正規化** | `src/txgnn/mapping/normalizer.py` | 通用藥名標準化 |
| **DrugBank 映射** | `src/txgnn/mapping/drugbank_mapper.py` | 成分 → DrugBank ID |
| **KG 預測** | `src/txgnn/predict/repurposing.py` | 知識圖譜方法 |
| **DL 預測** | `src/txgnn/predict/txgnn_model.py` | 深度學習方法 |
| **通用收集器** | `collectors/clinicaltrials.py`, `pubmed.py`, `drugbank.py`, `ictrp.py` | 全球資料來源 |
| **收集器基類** | `src/txgnn/collectors/base.py` | 收集器介面 |

### 1.2 需在地化元件（約 30-40%）

| 類別 | 模板檔案 | 需修改內容 |
|------|----------|------------|
| **專案設定** | `pyproject.toml.template` | 專案名稱 |
| **欄位映射** | `config/fields.yaml.template` | 藥監局資料欄位對應 |
| **資料載入** | `src/txgnn/data/loader.py.template` | 載入邏輯 |
| **疾病映射** | `src/txgnn/mapping/disease_mapper.py.template` | DISEASE_DICT（當地語言→英文） |
| **資料處理** | `scripts/process_fda_data.py.template` | ZIP/JSON 解析 |
| **預測腳本** | `scripts/run_kg_prediction.py.template` | 微調欄位名稱 |
| **FHIR 生成** | `scripts/generate_fhir_resources.py.template` | URL 和管轄區域 |
| **新聞同義詞** | `data/news/synonyms.json.template` | 疾病/藥物同義詞 |
| **網站設定** | `docs/_config.yml.template` | 標題、URL |
| **SMART App** | `docs/smart/launch.html.template` | Client ID |
| **CI/CD** | `.github/workflows/pages.yml.template` | 部署設定 |

---

## 二、階段化實施流程

### Phase 0：專案初始化

**目標**：設定專案基礎

#### 步驟：

1. **重新命名專案**
   ```bash
   # 建議命名：{Country}TxGNN
   # 例：JpTxGNN, KrTxGNN, ThTxGNN
   mv TxGNN_init {Country}TxGNN
   cd {Country}TxGNN
   ```

2. **設定 pyproject.toml**
   ```bash
   mv pyproject.toml.template pyproject.toml
   # 編輯 pyproject.toml，修改 name 和 description
   ```

3. **下載 TxGNN 資料**
   ```bash
   mkdir -p data
   curl -L -o data/node.csv "https://dataverse.harvard.edu/api/access/datafile/7144482"
   curl -L -o data/kg.csv "https://dataverse.harvard.edu/api/access/datafile/7144484"
   ```

4. **安裝依賴**
   ```bash
   uv sync
   ```

**品質檢查點**：
- [ ] 專案已重新命名
- [ ] `pyproject.toml` 已修改
- [ ] `uv sync` 執行成功
- [ ] TxGNN 資料下載完成（node.csv ~15MB, kg.csv ~500MB）

---

### Phase 1：FDA 資料整合

**目標**：整合當地藥監局資料

#### 1.1 調查資料來源

常見藥監局資料來源：

| 國家 | 藥監局 | 資料來源 |
|------|--------|----------|
| 日本 | PMDA | https://www.pmda.go.jp/ |
| 韓國 | MFDS | https://nedrug.mfds.go.kr/ |
| 泰國 | Thai FDA | https://www.fda.moph.go.th/ |

**產出**：記錄資料來源 URL、格式、欄位說明

#### 1.2 建立欄位映射設定

```bash
mv config/fields.yaml.template config/fields.yaml
# 編輯 fields.yaml，填入欄位對應
```

**fields.yaml 範例（日本 PMDA）**：
```yaml
country_code: JP
language: ja
regulatory_agency: PMDA

field_mapping:
  license_id: "承認番号"
  brand_name_local: "販売名"
  brand_name_en: "一般名"
  ingredients: "有効成分"
  indication: "効能・効果"
  dosage_form: "剤形"
  status: "承認状況"

withdrawn_statuses:
  - "取消"
  - "回収"
```

#### 1.3 實作資料載入器

```bash
mv src/txgnn/data/loader.py.template src/txgnn/data/loader.py
# 編輯 loader.py，實作載入邏輯
```

#### 1.4 實作資料處理腳本

```bash
mv scripts/process_fda_data.py.template scripts/process_fda_data.py
# 編輯並執行
uv run python scripts/process_fda_data.py
```

**品質檢查點**：
- [ ] `config/fields.yaml` 建立完成
- [ ] `loader.py` 能正確載入資料
- [ ] `process_fda_data.py` 執行成功
- [ ] `data/raw/{country}_fda_drugs.json` 產生

---

### Phase 2：疾病映射

**目標**：建立當地語言 → 英文疾病對照

#### 2.1 建立 DISEASE_DICT

```bash
mv src/txgnn/mapping/disease_mapper.py.template src/txgnn/mapping/disease_mapper.py
# 編輯 disease_mapper.py，填入 DISEASE_DICT
```

**目標數量**：150-200 個疾病詞條

**分類建議**：

| 分類 | 建議數量 |
|------|----------|
| 心血管系統 | 15-20 |
| 呼吸系統 | 10-15 |
| 消化系統 | 15-20 |
| 神經系統 | 10-15 |
| 精神疾病 | 8-12 |
| 內分泌系統 | 10-15 |
| 肌肉骨骼 | 10-15 |
| 皮膚疾病 | 10-15 |
| 泌尿系統 | 8-12 |
| 眼科 | 5-8 |
| 耳鼻喉 | 5-8 |
| 感染症 | 10-15 |
| 過敏 | 5-8 |
| 婦科 | 8-12 |
| 腫瘤/癌症 | 10-15 |
| 一般症狀 | 15-20 |

#### 2.2 建立新聞同義詞

```bash
mv data/news/synonyms.json.template data/news/synonyms.json
# 編輯 synonyms.json，填入當地語言同義詞
```

**品質檢查點**：
- [ ] DISEASE_DICT 有 150+ 詞條
- [ ] 涵蓋所有主要疾病分類
- [ ] `synonyms.json` 建立完成

---

### Phase 3：KG 預測流程

**目標**：執行知識圖譜預測

#### 執行步驟：

```bash
# 1. 準備詞彙表
uv run python scripts/prepare_external_data.py

# 2. 設定預測腳本
mv scripts/run_kg_prediction.py.template scripts/run_kg_prediction.py
# 編輯並執行

# 3. 執行預測
uv run python scripts/run_kg_prediction.py
```

#### 預期產出：

| 檔案 | 預期內容 |
|------|----------|
| `data/external/drugbank_vocab.csv` | ~7,958 個藥物 |
| `data/external/disease_vocab.csv` | ~17,081 個疾病 |
| `data/external/drug_disease_relations.csv` | ~80,127 個關係 |
| `data/processed/repurposing_candidates.csv` | 視藥品數量而定 |

**品質檢查點**：
- [ ] 詞彙表正確產生
- [ ] `repurposing_candidates.csv` 產生
- [ ] DrugBank 映射率 > 30%
- [ ] 疾病映射率 > 20%

---

### Phase 4：網站與 FHIR

**目標**：部署文件網站與 FHIR API

#### 4.1 Jekyll 設定

```bash
mv docs/_config.yml.template docs/_config.yml
# 編輯 _config.yml，修改標題、URL、語言
```

#### 4.2 FHIR 資源設定

```bash
mv scripts/generate_fhir_resources.py.template scripts/generate_fhir_resources.py
# 編輯 BASE_URL 和 JURISDICTION
uv run python scripts/generate_fhir_resources.py
```

#### 4.3 SMART App 設定

```bash
mv docs/smart/launch.html.template docs/smart/launch.html
# 編輯 CLIENT_ID
```

#### 4.4 本地測試

```bash
cd docs
bundle install
bundle exec jekyll serve
# 訪問 http://localhost:4000
```

**品質檢查點**：
- [ ] Jekyll 本地建置成功
- [ ] `/fhir/metadata` 可存取
- [ ] FHIR 資源正確產生

---

### Phase 5：證據收集

**目標**：設定證據收集器

#### 5.1 建立當地 FDA 收集器

建立 `src/txgnn/collectors/{country}fda.py`：

```python
from .base import BaseCollector, CollectorResult

class {Country}FDACollector(BaseCollector):
    source_name = "{country}fda"

    def search(self, drug: str, disease: str | None = None) -> CollectorResult:
        # 實作搜尋邏輯
        pass
```

#### 5.2 區域臨床試驗註冊

ICTRP 涵蓋的區域註冊：
- 日本：JPRN (UMIN-CTR, JapicCTI)
- 韓國：CRIS
- 泰國：TCTR

**品質檢查點**：
- [ ] 當地 FDA 收集器建立
- [ ] ClinicalTrials.gov 收集器正常
- [ ] PubMed 收集器正常

---

### Phase 6：新聞監測

**目標**：設定健康新聞監測

#### 6.1 設定關鍵字模式

建立 `scripts/generate_news_keywords.py`，參考 TwTxGNN 版本。

#### 6.2 新增當地新聞來源

建立 `scripts/fetchers/{country}_news.py`

**品質檢查點**：
- [ ] `keywords.json` 產生
- [ ] 新聞爬蟲正常運作

---

### Phase 7：驗證與部署

**目標**：端對端驗證並部署

#### 7.1 設定 GitHub Actions

```bash
mv .github/workflows/pages.yml.template .github/workflows/pages.yml
# 編輯部署設定
```

#### 7.2 完整流程測試

```bash
uv run python scripts/process_fda_data.py
uv run python scripts/prepare_external_data.py
uv run python scripts/run_kg_prediction.py
uv run python scripts/generate_fhir_resources.py
```

#### 7.3 品質指標

| 指標 | 台灣參考值 | 目標 |
|------|-----------|------|
| FDA 藥品總數 | 71,552 | 記錄 |
| 有效藥品比例 | 33% | > 20% |
| DrugBank 映射率 | 73.87% | > 50% |
| 疾病映射率 | 44.85% | > 30% |
| 預測候選數 | 142,328 | 記錄 |

**品質檢查點**：
- [ ] 端對端流程通過
- [ ] GitHub Pages 部署成功
- [ ] SMART App 可從 SMART Launcher 啟動

---

## 三、關鍵檔案詳解

### 3.1 `config/fields.yaml`

欄位映射設定檔，定義藥監局資料欄位與標準欄位的對應關係。

### 3.2 `src/txgnn/data/loader.py`

資料載入器，根據 `fields.yaml` 載入並過濾藥品資料。

### 3.3 `src/txgnn/mapping/disease_mapper.py`

疾病映射模組，包含 `DISEASE_DICT`（當地語言→英文對照表）。

### 3.4 `scripts/process_fda_data.py`

資料處理腳本，將原始資料轉換為標準 JSON 格式。

---

## 四、GitHub Actions 設定

### 需設定的 Workflow：

| Workflow | 功能 | 需修改 |
|----------|------|--------|
| `pages.yml` | Jekyll 部署 | URL |
| `link-check.yml` | 連結檢查 | 無 |
| `check-new-evidence.yml` | 證據檢查 | 無 |

### 需設定的 Secrets：

| Secret | 用途 |
|--------|------|
| `GITHUB_TOKEN` | 自動提供 |
| `NCBI_API_KEY` | PubMed API（可選，提高速率限制） |

---

## 五、驗證清單

### 總體完成檢查

- [ ] Phase 0：專案初始化完成
- [ ] Phase 1：FDA 資料整合完成
- [ ] Phase 2：疾病映射完成
- [ ] Phase 3：KG 預測完成
- [ ] Phase 4：網站與 FHIR 完成
- [ ] Phase 5：證據收集完成
- [ ] Phase 6：新聞監測完成
- [ ] Phase 7：驗證與部署完成

### YMYL 檢查（醫療內容必檢）

- [ ] 免責聲明：「僅供研究參考，不構成醫療建議」
- [ ] 預測結果標註：「需經臨床驗證」
- [ ] 資料來源標註完整

---

## 六、附錄：區域特殊考量

### 日本 (PMDA)
- 資料格式：可能有 Shift-JIS 編碼
- 藥名：漢字/平假名/片假名混用
- 臨床試驗：JPRN (UMIN-CTR, JapicCTI, JMACCT)

### 韓國 (MFDS)
- 資料格式：UTF-8
- 藥名：韓文 + 英文音譯
- 臨床試驗：CRIS

### 泰國 (Thai FDA)
- 資料格式：UTF-8
- 藥名：泰文 + 英文
- 臨床試驗：TCTR

### 常見挑戰

1. **成分名稱變異**：同一藥物可能有不同鹽類形式
2. **品牌名映射**：當地品牌名需對應到國際名稱
3. **適應症文字解析**：不同語言的標點符號慣例不同
4. **日期格式**：各地區日期格式不同
5. **狀態碼**：有效/註銷的術語不同

---

## 常用命令

```bash
# 安裝依賴
uv sync

# 處理 FDA 資料
uv run python scripts/process_fda_data.py

# 準備詞彙表資料
uv run python scripts/prepare_external_data.py

# 執行知識圖譜預測
uv run python scripts/run_kg_prediction.py

# 生成 FHIR 資源
uv run python scripts/generate_fhir_resources.py

# 本地測試網站
cd docs && bundle exec jekyll serve

# 執行測試
uv run pytest tests/ -v
```

---

## 注意事項

- 本專案結果僅供研究參考，不構成醫療建議
- 老藥新用候選需經過臨床驗證才能應用
- 所有網站頁面需包含 YMYL 免責聲明

---

## 藥物頁查核機制（2026-11-12 起）

用戶 2026-11-12 決定：30 站各有自己的查核機制，核心流程比照 TwTxGNN（Tw 的 CLAUDE.md「藥物頁人工查核紀錄」「藥物頁許可證表與張數」兩節）；
UsTxGNN 是第一個試做站（做法見 UsTxGNN/CLAUDE.md 同名一節）。本站的規則與程式都在本 repo，頁面文字用泰文（以空白分句、不用句號），依據是Thai FDA 藥品查詢系統 pertento 的查詢結果（2026-10-31 起）。
本站的在地字樣、頁首規則細節、歷史刪改的提交清單集中在 `src/thtxgnn/regulatory/site.py`。

| 環節 | 本站檔案 | 說明 |
|------|----------|------|
| 查核紀錄 | `docs/_data/drug_reviews.json` | 單一真實來源，欄位同 Tw（correct／annotate／rereview／rereview_result／header_level／description_level、history、status） |
| 套用 | `scripts/apply_drug_reviews.py` | 套到 `docs/_drugs/*.md`：查核框 `<!-- review:begin id -->`、每頁在免責聲明前的查核紀錄表；可重複執行；`--check` 只檢查、`--touch` 連 last_modified_at 一起改 |
| 頁首等級 | `src/thtxgnn/regulatory/page_format.py` | 頁首＝快速總覽「ระดับหลักฐาน」格的**第一個**等級（主預測；2026-11-12 實測 125 頁全部符合，不照 Tw 整格取最高）；頁首已是 N/A 的頁不重算；parent 只對 evidence-high／medium／low 與 known-uses（evidence-l4、evidence-l5 是另列的頁） |
| 撤回預測 | `src/thtxgnn/regulatory/withdrawn.py` | verdict=withdraw 的預測不進證據監測（`scripts/extract_drug_list.py`）、搜尋索引與 FHIR（母目錄 `.claude/rebuild_search_index.py`、`.claude/sync_fhir_levels.py` 會讀本站這支） |
| 許可證 | `snapshots/th_licenses.json.gz`、`scripts/build_license_snapshot.py`、`src/thtxgnn/regulatory/licenses.py` | 快照存本藥許可證號與事實層；gate 依快照驗市場段落表格的許可證號屬於本藥、狀態列與張數列＝事實層寫法、表格列狀態不跟事實相反（本站沒有程式產生的許可證表，不驗表格列內容） |
| 刪改轉紀錄 | `scripts/reviews_from_edits.py` | 依 git 前後版本（或改寫前後目錄）把正文刪改轉成 correct 紀錄 |
| 待查清單 | `docs/_data/drug_reviews_uncertain.json`、`scripts/check_original_indications.py` | 原適應症交叉驗證與待重審項目；證據包沒有許可證適應症文字時照實回報可比對 0 頁 |
| gate | `scripts/check_seo_docs.py` 最後 4 項 | 紀錄都已套用、許可證＝快照、頁首＝快速總覽等級、撤回預測沒有對外發布 |

原則（同 Tw）：基本事實照主管機關資料更正；模型預測原文不刪不改寫，只加註；證據等級與決策只經重審（rereview → rereview_result）變更。

改頁之後要跑：

```bash
python3 scripts/apply_drug_reviews.py          # 重套查核紀錄（sync_notes_to_docs.py、每週排程結尾都會自動跑）
python3 scripts/build_license_snapshot.py --ws <工作目錄>   # 證據包或事實層變了才要（每週排程會自動跑）
python3 scripts/check_seo_docs.py              # 必須 exit 0
```

2026-10-31～11-06 依新事實直接刪掉的矛盾子句，2026-11-12 已用 `scripts/reviews_from_edits.py --git` 轉成 260 筆紀錄（148 頁；其中 7 筆因報告在 11 月經 AI 重產、原句已不在頁面，標 resolved_by_regeneration）。
`scripts/sync_notes_to_docs.py` 依 notes 重寫整頁後會重套紀錄，notes 裡的舊錯句會被紀錄再更正一次。

2026-11-12 建機制時的許可證檢查另抓到 17 頁在 2026-11-03 AI 重產藥師報告（a4ddd96f 等）時由 LLM 另寫的一列許可證表，號碼（「1A nn/67」）不是本藥在
pertento 的許可證，其中 6 個剛好是別的藥的號碼；已用查核紀錄（`th-fab-20261112-*`）刪掉這些表，程式產生的許可證表不動。
刪改轉紀錄的驗證（改寫前版本套紀錄＝現行正文）有 102 頁的差異只是 d44080e1 重建許可證表時程式加的說明句（「ตารางนี้แสดงไม่เกิน 30 รายการ…」「ไม่พบทะเบียนตำรับยา…」），不是刪改，不轉紀錄。
2026-11-12 另以查核紀錄更正：6 頁（ampicillin、ciprofloxacin、dexamethasone、ferrous_sulfate_anhydrous、magnesium_sulfate、pravastatin）的正文把 pertento 狀態「รอตรวจสอบสถานะ」（事實層 unknown）
算成註銷（`th-lic-20261112-*`）；albendazole 狀態列在 11-03 AI 重產時寫壞的「ราย��าร」改成「รายการ」（`th-typo-20261112-albendazole-1`）。錨在這些句子上的舊紀錄改錨到句中沒被更正的部分，前版存在 history。
pravastatin 頁在 10-31 程式重建時本來就沒有許可證表（只有狀態列），11-03 LLM 另寫的表刪掉後維持沒有表，不另外補。

## 新資料查不到的許可證（2026-11-17）

11-16 每週排程「新資料查不到」2 張：2A 439/69 (E)（MYOGESIC-G）、2A 440/69 (E)（MYOGESIC-B），paracetamol＋orphenadrine 複方（acetaminophen、orphenadrine 兩頁），證據包原本記為 คงอยู่。
pertento 的查詢結果連註銷（ยกเลิก）、รอตรวจสอบสถานะ 的許可證都列，所以號碼查不到＝紀錄從系統不見，不是註銷。2026-11-17 從雲端直接查 pertento（可連）：
依成分查 Orphenadrine（294 筆）沒有這兩號、詳細頁介面依 newcode（U1DR2A1032690043911C、U1DR2A1032690044011C）查回傳全部空值；同品名的 2A 6/60 (E)（MYOGESIC-G，newcode U1DR2A10X2600000611C 2569-10-26 核准、คงอยู่）與 2A 4/60 (E)（MYOGESIC-B，คงอยู่）仍在，證據包本來就有。
pertento 沒有其他公開的完整清單可對，這兩號的實際狀態判斷不了，不推定為註銷。
2026-11-21 pm 以瀏覽器在 pertento 藥品查詢頁（https://pertento.fda.moph.go.th/FDA_SEARCH_DRUG/SEARCH_DRUG/FRM_SEARCH_DRUG.aspx；網站根目錄只剩 IIS 預設頁）複查：兩個號碼以「2A 439/69 (E)」「2A 439/69(E)」「2A 439/69」等寫法查都是 0 筆；品名 MYOGESIC 共 16 筆，沒有這兩號；MYOGESIC-G 2A 6/60 (E)、MYOGESIC-B 2A 4/60 (E) 為 คงอยู่（核准 2569-10-26、到期 2572-10-25），網站沒有資料可證明是改號。維持 unknown（結果在母目錄 .claude/manual_license_lookup_20261117/four_unknown_result_20261121.csv）。
- `scripts/license_adapter.py`：fetch() 成功時把查到的全部號記成 CURRENT（少於 20,000 個不判定）；preprocess 對 pertento 來源、不在 CURRENT 的號標
  `license_status: unknown`（事實層「狀態未知」，不算有效也不算註銷）＋`pertento_not_listed`（第一次發現日），status 改「ไม่พบเลขทะเบียนนี้ในระบบค้นหาข้อมูลผลิตภัณฑ์ยาของ อย. (สถานะไม่ทราบ)」（原值存 `status_before_pertento_not_listed`），又出現就還原。
  `confirmed_absent()` 讓排程把這些列成「主管機關現行清單確認已不列」、不算查不到（排程摘要固定寫「標註銷」，本站實際標的是 unknown）。
- 2 頁狀態列／張數列照事實層同步（有效 703→701、107→105）；正文沒有跟新事實矛盾的句子，沒寫查核紀錄。

## 作用機轉段的資料來源與查核機制（2026-11-19）

用戶 2026-11-19 決定把 NZTxGNN 同日的作法推到各站（seo-ops 轉交：搜「<藥名> mechanism of action」落在藥物頁排名 30–99，因為頁面寫「作用機轉資料不可得」）。
2026-11-19 量測：本站公開藥物頁（排除 noindex、轉址頁）有 123 頁在正文章節寫這種句子（證據包 drugbank.source＝vocab_only、沒有作用機轉文字，AI 照實寫「沒有資料」；本站最常見的寫法：「ปัจจุบันยังขาดข้อมูลกลไกการออกฤทธิ์โดยละเอียดในข้อมูลที่รวบรวมสำหรับรายงานนี้」）。
作用機轉是藥物本身的基本藥理事實、不是模型預測，所以照查核機制補：每段都節錄官方仿單或資料庫原文、附可點的出處與取用日期，不自己寫。

- 來源（理由同 NZTxGNN/CLAUDE.md 同名一節）：美國 FDA 核准仿單（openFDA drug label，連結到 NLM DailyMed 同一份 SPL setid；FDA 仿單是美國政府公開資料），美國沒有仿單時用 ChEMBL drug mechanism 表（CC BY-SA 3.0）；證據包的 DrugBank 欄位只有 vocab，DrugBank 文字授權也不允許轉載，不用。
  2026-11-19 這次用 openFDA 的 drug label 全量下載檔（download.open.fda.gov，同一批資料，只留 human prescription 仿單；`--fda-bulk <目錄>`），不吃 API 每日 1,000 次配額；之後少量重跑可直接用 API（不給 `--fda-bulk`）。快取目錄各站共用。
- `scripts/build_mechanism_reviews.py --cache <目錄> [--fda-bulk <目錄>]`：掃公開頁正文章節（排除結論／下一步的待辦、安全性、摘要、總覽表、查核紀錄、免責聲明等）裡同時有「作用機轉」「資料」「沒有」字樣的短句（本站語言的字樣在檔內 L 的 KW／DATA／NEG／EXCL）→ 依 front matter monitor_inn（INN 另對 USAN，表在 US_NAME）查 openFDA，選仿單規則同 NZ：只用單一成分、主成分名（去鹽類；酯類要相同）跟本頁相同的處方藥仿單；排序全身給藥→節錄夠長→有 12.1→有品牌名→版本新；美國只有複方仿單的只節錄 12.1 裡講本藥成分的句子並寫明是複方；節錄照原文 2～4 句、不改寫。
  紀錄寫進 `docs/_data/drug_reviews.json`（action＝mechanism，id `th-moa-<日期>-<藥>-1`，sources 附 url、accessed、excerpt、label_version、section、set_id 或 chembl_id）；仿單與 ChEMBL 都沒有的，列進 `docs/_data/drug_reviews_uncertain.json`（source＝mechanism of action，附原因）。已有紀錄或已列待查的頁不重抓。`--list` 只列仍寫「不可得」的頁。
- 替換句格式：本站語言（ไทย）的出處句＋節錄的忠實翻譯（標明「非官方翻譯」）＋英文原文（照引、為準）＋DailyMed 連結、仿單版本、取用日期（用戶 2026-11-19 決定「當地語言摘要＋英文原文」）。只換「不可得」那一句（英文站句首子句後接 so／but 的後半句是 AI 推論，保留），不加框；查核紀錄表列原句與出處。模型預測與其他正文不動。
- 翻譯：節錄的翻譯是 AI 輔助的忠實翻譯（不增不減，藥名、基因與受體符號、數字、「[…]」照原文），2026-11-19 批次產生，存在紀錄 sources 的 translation（translation_lang、translation_note 註明非官方、英文原文為準）；頁面上同時列英文原文。`--translations <檔>` 讀翻譯、`--need <檔>` 列出還沒翻的節錄（這些頁那次不寫紀錄，gate 會擋，翻好再跑）。
- 2026-11-19 結果：117 頁寫入紀錄（美國仿單 114、ChEMBL 3），6 頁列待查（美國沒有單一成分處方藥仿單、仿單段落不是作用機轉，且 ChEMBL 沒有已核准分子的機轉紀錄；多是胺基酸、維生素、礦物質、賦形劑、生物製劑或只在別國上市的藥）。
- `scripts/apply_drug_reviews.py` 支援 mechanism；gate 第 22 項（`scripts/check_seo_docs.py`，函式在 build_mechanism_reviews.gate_errors）：公開頁仍寫「不可得」、既沒有 mechanism 紀錄也沒列待查的，擋下；有紀錄沒套上的由查核紀錄那一項擋。
- 注意：節錄的是美國仿單，劑型與適應症可能跟本站市場的產品不同（例如取到外用仿單）；文字上已寫明是美國 FDA 核准仿單。`sync_notes_to_docs.py` 整頁重寫後會重套紀錄（claim 是頁面原句）；報告重產、原句改寫後要再跑 build_mechanism_reviews.py。
- 2026-11-20 補做：程式更新：同頁不只一句「不可得」時每句各一筆紀錄（-1、-2…）；同頁別筆紀錄的更正文字、錨點與已套上的節錄不再當成「不可得」句；gate 改成公開頁仍寫「不可得」、又沒列待查就擋（不再只看該頁有沒有紀錄）。
- 2026-11-20 試跑母目錄「交付前驗證」規則時補做：偵測改成原條件不動、另加新增寫法（L2，比中的再用 NOT 排除以缺資料為前提的模型推論），字樣用獨立、更寬的偵測全量掃出的候選句逐句標註校準（A 沒有漏、B 沒有誤中）；全量複查沒有漏抓、沒有要重排或重複引用的節錄。程式另加 reorder_src_tail、同頁已引用同一段節錄時改指向上方（產生器 txgnn/.claude/moa_rollout_20261119/fix_20261120/）。
- 2026-12-01 放寬比對重抓（用戶決定「放寬比對重跑，查不到的結案」）：`scripts/build_mechanism_reviews.py` 原規則不動，另加一組只在原規則找不到時才試的規則（PRODRUG_MOIETIES：前驅藥載體與鹽類字樣，例 olmesartan medoxomil、perindopril erbumine，每筆附理由，不同的活性酯照舊不放寬；US_NAME_EXTRA：INN→USAN 補表，例 calcipotriol→calcipotriene；keep_own_tokens：藥名本身就是鹽類字樣的 arginine、magnesium sulfate 等以前被當成沒有 INN），`--retry-uncertain` 重抓已列待查的頁。結果：作用機轉待查 open 6 項 → 0；找到來源 4 頁（4 筆：美國仿單 4、ChEMBL 0），仍查不到的 2 頁標 unresolvable（searched 列出試過的名稱與來源），頁面已不寫「不可得」的 0 項標 resolved。
- 2026-12-01 補做（用戶要求不留待決事項）：`scripts/apply_drug_reviews.py` 的 mechanism 分支補上「頁面停在前版節錄時換成新版」（以前同 id 重發的 mechanism 紀錄套不上，要手改頁面）；ChEMBL 來源紀錄的查核紀錄表摘要原本照樣板寫成美國仿單節錄，3 筆改成 ChEMBL 資料庫寫法（只改顯示摘要），`scripts/build_mechanism_reviews.py` 之後的 ChEMBL 紀錄用 SUMMARY_CHEMBL。

## 說明頁與證據等級頁的在地資料（2026-11-19）

用戶 2026-11-19 決定的第一批改版（母目錄 `.claude/gen_local_pages_20261119.py` 產生，不逐站手改）：說明頁（about／guide／sources／downloads／methodology，自有結構站只有證據等級頁與隱私頁）加本站資料區塊（`<!-- local-facts -->`）、證據等級頁的事實段與藥名表（`<!-- tier-facts -->`、`<!-- tier-table -->`）、隱私頁的適用法律／權利／著作權與資料來源段（`<!-- privacy-law -->`）；en／es／de 樣板站的共用長段落縮成一段（`<!-- local-condensed -->`）。
資料檔 `docs/_data/local_facts.json`、`docs/_data/evidence_tier_facts.json` 由 `scripts/local_facts.py`（＝母目錄 `.claude/local_facts_lib.py`）依藥物頁、許可證快照、查核紀錄、FHIR 算；`apply_drug_reviews.py`、許可證快照程式結尾會自動 `--write`，`check_seo_docs.py` 跑 `--check` 擋過期。跨站欄位（cross：本站獨有預測、30 站中位數）與頁面區塊只由母目錄產生器更新；藥物頁改等級、noindex 或預測後要在母目錄重跑。

## 藥物頁 description 句尾在地化（2026-11-19）

用戶 2026-11-19 決定（「藥物頁簡述在地化」，SEO 工具判定 30 站藥物頁近似重複，原因之一是 description 句尾都是同一句「原適應症：本地資料未記載」）：公開藥物頁（排除 noindex、轉址頁）front matter description 句尾的「ข้อบ่งใช้เดิม: ไม่มีบันทึกในข้อมูลท้องถิ่น」換成本站許可證快照事實層（`snapshots/*_licenses.json.gz`，經 `src/*/regulatory/licenses.py` 的 snapshot()）的品項數句子，資料名稱照本站口徑：Thai FDA pertento 查得的ทะเบียนตำรับยา。藥名、預測新適應症、等級字樣不動（母目錄 sync_description_levels.py 照舊對得到）；已有原適應症原文的頁不動。
例：albendazole「ข้อบ่งใช้เดิม: ไม่มีบันทึกในข้อมูลท้องถิ่น」→「ทะเบียนตำรับยาในระบบของ อย.: 173 รายการ (ยังมีผล 61)」；2026-11-19 改了 47 頁。
由母目錄 `.claude/drug_meta_description.py --apply --site ThTxGNN` 產生（站上複本 `tools/txgnn/.claude/drug_meta_description.py --apply --root .`），改動記在 `docs/_data/description_local_log.json`（pages＝目前句尾與原字樣、entries＝每次改動前後整行，可還原）。快照數字變了重跑會換新數字；`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾會自動 --apply，`check_seo_docs.py` 跑 --check 擋「還是未記載句尾」或「數字跟快照不符」。只改 front matter，lastmod_fix 不算正文改動、last_modified_at 不動。
同日修：`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾重算 local_facts 的 atexit 掛鉤在結束時取不到 `__file__`（NameError，之前其實沒跑成），改成先算好路徑。

## 許可證表與正文張數由程式維護（2026-11-24）

用戶 2026-11-24 決定（各站同日，「許可證張數與狀態不再每週過期」）：每週許可證排程只改得到概覽表狀態列／張數列與許可證表狀態格，表的列不會重排、正文寫死的張數會過期。
本站 10-31 起的許可證表本來就是程式產生的（母目錄 th_rebuild_licenses_20261031.py，一次性、沒有標記），這次把它變成每次都跑的程式，並加上正文張數改寫。
- A. `scripts/sync_license_tables.py`：「## ข้อมูลการวางจำหน่ายในประเทศไทย」段落的第一張表（或 10-31 的「ไม่พบทะเบียนตำรับยา…」一句）換成程式區塊，前後 `<!-- licenses:begin -->`／`<!-- licenses:end -->`；
  表頭與寫法照 10-31（`| เลขทะเบียน | ผลิตภัณฑ์ | รูปแบบยา | สถานะ |`，品名、劑型、狀態都是 pertento 原文，狀態未知的號寫 license_adapter.NOT_LISTED 那句）；只收 source＝Thai FDA pertento 的紀錄、同號取一列、有效在前、最多 30 列；
  超過 30 張時表下一句 MORE（10-31 原句）＋「ข้อมูลที่ใช้ในรายงานนี้มีทะเบียนตำรับยาทั้งหมด N รายการ」；段落沒有表的頁（chlorpheniramine、pravastatin）放在段落開頭。
  快照 `snapshots/th_licenses.json.gz` 另存 rows（前 30 列）／total；gate 第 19 項（licenses.py program_block_problems）擋「段落有表或有紀錄卻不是程式區塊」「程式區塊≠快照重算」「區塊外另有表」。
  接上：`scripts/license_adapter.py` 的 `sync_tables`（每週排程依證據包重排）與 `PAGE_NOTE`（3b 放行區塊標記與說明句）、`apply_drug_reviews.py`（非 --check）結尾與 `build_license_snapshot.py` 結尾（`--from-snapshot`）、
  `sync_notes_to_docs.py` 整頁重寫時用 `carry_block` 移植舊頁的程式區塊。
- B. `scripts/rewrite_license_counts.py`＋`src/thtxgnn/regulatory/count_prose.py`（照 Kr／My／Hk 移植，泰文句型）：泰文以空白分句、數字前後也有空白，所以逐行逐個「數字＋รายการ／ฉบับ／ใบ」看左右字；
  角色 ยังใช้ได้…→有效、ยกเลิก…→註銷、「…รายการมีสถานะ “รอตรวจสอบสถานะ”」→狀態未知（事實層 unknown）、ทั้งหมด／รวม／「V จาก N」→總數；許可證字樣要在左邊 45 字內或緊接上一個許可證數字，
  左邊有試驗／文獻／模型字樣的數字不看；保留、相對數、劑型或廠商子集、顯示筆數不改，同一行有判斷不了的整行不動；查核紀錄的 anchor（沒有 anchor 時 replacement）裡的數字不改（要改時整行列 protected）。
  不寫查核框；`apply_drug_reviews.py`（非 --check）結尾、`build_license_snapshot.py` 結尾（`--no-rewrite` 不跑；沒給 `--ws` 時只依現有快照跑 A、B）自動跑；gate 第 23 項擋「再跑一次會變」。
- 2026-11-24 套用（資料 data-20261123-183622）：程式區塊 149 頁（公開 143＋noindex 6；表列有變 5 頁：cyclosporine、fluticasone、lamivudine、terbinafine 的有效／註銷排序跟上新狀態，新補表 2 頁）；
  正文張數改寫 2 句（ceftriaxone 註銷 119→118、paliperidone「1 จาก 1 ใบ」→「8 จาก 19 ใบ」），判斷不了 0 句。
  查核紀錄：錨在程式表列或表下說明句的 10 筆改錨到 `<!-- licenses:end -->`（框落在區塊之後）、錨點含張數的 18 筆改錨到同一行不含數字的文字、更正文字裡寫死張數的 260 筆（site.FIGURES「จำนวนทะเบียนตามข้อมูล N รายการ ยังมีผล V รายการ」253 筆、
  「ทะเบียน N รายการ ยังมีผล…」7 筆）拿掉數字改成「ตัวเลขล่าสุดอยู่ในตารางภาพรวมฉบับย่อ…」，以上合計 260 筆同 id 重發、前版存 history；site.FIGURES 改成不寫數字（reviews_from_edits 新紀錄不再寫死）。
  11-03 AI 重產時描述它自己另寫的許可證表（11-12 已刪）的說明句 7 句（ampicillin、aripiprazole、ciprofloxacin、dexamethasone、diazepam、nystatin、sertraline：「ตารางข้างต้นแสดงเฉพาะรายการที่มีรายละเอียด…」等）以 `th-lic-20261124-*` 刪除。
  另寫的寬偵測（同行有許可證字樣、數字不在事實層任一讀法）全量掃公開頁剩 18 行，全是文獻篇數（วรรณกรรม N ฉบับ）或偵測窗口切斷的數字，沒有跟事實不符的張數句。checker 全量前後都是 0；gate exit 0。
  last_modified_at：149 頁可見內容有變（表下總數句、查核框文字），改 2026-11-24。

## 缺市場段落的公開頁補程式表（2026-11-24 第三輪）

用戶 2026-11-24 決定（比照 JpTxGNN 第二輪 `add_section`）：公開頁（非 noindex、非轉址）整頁沒有「## ข้อมูลการวางจำหน่ายในประเทศไทย」、證據包卻有 pertento 紀錄的，
`scripts/sync_license_tables.py` 的 `add_section` 在「## ข้อพิจารณาด้านความปลอดภัย」之前（沒有就結論、查核紀錄、免責聲明段之前）補段落與程式表；noindex 頁、證據包沒有紀錄的頁不補。
gate（`src/thtxgnn/regulatory/licenses.py` 第 5 項）擋「公開頁快照有程式表列卻沒有市場段落」；`license_adapter.PAGE_NOTE` 放行新標題行。
2026-11-24 全量量測 2 頁（azathioprine 16 張、ketamine 14 張），補上；兩頁正文沒有跟新表矛盾的句子，沒有新查核紀錄。checker 前後都是 0、gate exit 0。

## adapter 存 pertento 欄位與成分、新許可證依原規則補收（2026-11-25 第六輪）

用戶 2026-11-25 決定（第六輪第 1 條「新許可補收：全部照原規則補」；第五輪調查 pertento 查詢結果裡不在證據包的人用字號，結論是真的漏收 6 張）。
- `scripts/license_adapter.py`：RAW_FILE（data/raw/pertento_status.json）原本每列只有 id／status／term，改成另存查詢結果的品名（泰／英）、持有人、法定類別、劑型、newcode。
  查詢結果沒有成分欄，成分要逐張開詳細資料（_pertento.detail 的 XML_DRUG_FORMULA）：存在 `data/raw/pertento_formula.json`（newcode → fml 成分原文、status_name、app_date、fetched，Release 帶著、每週沿用），
  每次先補「某證據包的查詢詞查得到、但該證據包還沒有」的人用許可證，再補其他人用許可證最多 1,500 張（環境變數 PERTENTO_DETAIL_BACKFILL；人用 newcode 共約 25,300 個，2026-11-25 已有 2,541 個，約 15 週補齊）；
  詳細資料抓不到不擋排程、成分空白的過 7 天重抓；有快取的列寫上 formula。`fetch(reuse=False)` 一定重查；預設 fetch() 若 data/raw/pertento_status.meta.json 在 6 小時內、筆數相符就沿用 RAW_FILE（同次排程不重查 pertento）。
- `scripts/add_current_licenses.py [--download] [--dry-run] [--report]`：照 2026-10-31 重建（母目錄 .claude/th_rebuild_licenses_20261031.py）的規則補收——證據包 query_terms 查得到、records／excluded_records 都沒有的人用許可證（號碼第二碼 A/B/C；同號多列取有效那列），
  詳細資料有一個成分名（去序號、SODIUM 等陽離子字首）以查詢詞開頭、後面是結尾或非字母＝本藥，補一筆（欄位同重建，另記 added、added_basis）。10-31 只核對「兩邊都出現」的列，這裡全部核對，只會比原規則少收。
  成分欄空白的不收、列出；還沒有詳細資料的這次不判定；成分不是本藥的照原規則不收。原收集器沒有筆數上限（total_matches＝不重複許可證數），沒有要回填的號；停損：total_matches ≠ records 裡 pertento 號碼數的整包不補（2026-11-25 全部 151 包相符）。只加不刪、可重複執行。
  `.github/workflows/license-refresh.yml` 在 license_refresh 前以 `--download` 跑（查詢失敗不擋排程），有補收或成分快取變大就照常發新 Release。
- 2026-11-25 第一次跑（pertento 當天查詢 30,174 列、27,231 個號）：4 個證據包補 6 張，跟第五輪調查一致——dabigatran＋TESIGRAN 150／110／75（1C 486～488/69 (NG)）、testosterone＋ANDROGEL 50 MG（1C 363/69 (NC)）、
  metformin＋METFORMIN TABLETS 250 MG（1A 497/69 (E)）、acetaminophen＋KAMOL H.K.（1A 470/69，查詢詞 Paracetamol，成分 PARACETAMOL DC-90）；第二次跑 0 張。
  不收：成分不是本藥 1,051 列（查詢詞部分比對帶進來的別的藥：estradiol 455 多為 ethinyl estradiol 複方、progesterone 121、tretinoin 83（isotretinoin）、testosterone 58、erythropoietin 57、prednisolone 52（methylprednisolone）等）；
  成分欄空白 1 張：cetirizine 查詢詞查到的 ATVOCET（1A 261/69 (NG)，2026-06-18 核准、คงอยู่），詳細資料 XML_DRUG_FORMULA 空白、判斷不了是不是 cetirizine，不收；
  morphine：pertento 依「Morphine」查只有 8 張 apomorphine（APO-GO、UPRIMA、IXENSE），沒有 morphine 本身的許可證，證據包維持 0 張（成分不是本藥，不收）。
- 頁面：證據包 local_regulatory 重算、概覽狀態列／張數列、程式表、description 由排程程式（在工作目錄跑 license_refresh，沿用當天查詢）同步 6 頁（另 2 頁是同週的狀態變更：fluoxetine 1A 390/40、fluticasone 2C 15108/62 (NG) 轉為 ยกเลิก）；
  正文張數改寫 2 行（表下總數句）。已知用途頁第二張概覽表的「สถานะตลาดในประเทศไทย」列（10-31 重建時寫的、跟狀態列同一句）每週排程不認，一直停在舊數字：同類全量掃 23 頁、3 頁不一致（acetaminophen、dabigatran、testosterone），
  `scripts/sync_license_tables.py` 加 sync_known_row（照同頁狀態列同步，run() 每次都跑）、gate（licenses.page_problems）加 known_row_problems 擋兩列不一致。正文沒有跟新事實矛盾的句子（6 頁逐句看許可證、劑型、全稱字樣），沒有新查核紀錄。
- 驗證：checker 全量前後都是 0、--row-status 0；gate exit 0；apply --check、rewrite_license_counts --check 0；add_current_licenses 第二次跑 0 張。證據包、data/raw 經 data-overlay 推進 Release。

## 正文寫死的許可證狀態改成不寫死（2026-12-01）

用戶 2026-12-01 決定（DE、ES 試點後，其餘站照同做法分批做）：每週主管機關資料一改某張許可的狀態，正文寫死狀態或張數的句子（「全部有效」「唯一一張已註銷」「N 張中 N 張有效」「沒有註銷」等）就跟新事實矛盾，checker 擋頁、排程失敗；程式張數改寫（count_prose）管不到這類全稱／唯一／在市說法。
- 找法：母目錄 `.claude/status_claim_sim.py <站> <輸出.json>` 模擬「每頁許可證狀態變一張（一張失效，或多一張新許可）」，先套 count_prose、再跑 checker M3，留下會被擋的句子（程式區塊不算）；另寫獨立寬掃（全稱／唯一＋許可＋狀態字樣）逐句讀過。
- 2026-12-01 處理：新紀錄 `th-lic-20261201s-*` 12 筆、既有紀錄同 id 重發約 15 筆（前版存 history）。只拿掉寫死的狀態與張數，其他事實保留，改成指向概覽表與程式許可證表；待辦與決策理由只拿掉前提，模型預測、證據等級、決策不動。ranitidine 待辦的更正文字原本含「วางจำหน่าย」被 M3 當成在市說法、條目前空白也被吃掉，同 id 重發修正。
- 部分收錄頁：本站沒有部分收錄頁要改的句子。
- 驗證：同一支模擬重掃 0 句；checker 全量 0、row-status 0；gate 通過；full_check.sh 通過。本機排程兩次沒跑成（pertento 翻頁失敗、補收成分明細超過 50 分鐘），跟頁面無關，這次只以 full_check 驗收。
- 之後新寫或重產的報告若又出現這類句子，重跑模擬即可找出。

## 搜尋索引的原適應症改讀頁面（2026-12-01）

用戶 2026-12-01 決定「全部改讀頁面」（照 TwTxGNN 第七輪、JpTxGNN 51bc129）：搜尋索引 `docs/data/search-index.json` 的 drugs[].original 以前取自證據包（知識圖譜的英文已知適應症，或收錯品項的適應症），跟頁面對不上，SMART App 與站內搜尋顯示的是這個值。
- `scripts/sync_search_index_originals.py`：值＝頁面快速總覽「原適應症」列（列名照母目錄 drug_meta_description.py 的 ORIG_LABEL；原文照抄，只拿掉只有連結的「…PDF」與 markdown）；沒有這列用 front matter description 的「<原適應症標籤>：…」；都沒有＝空字串（SMART 顯示「—」）。截 50 字。母目錄 rebuild_search_index.py 會沿用既有 original，同步後重產不會被改回。
- `scripts/apply_drug_reviews.py`（非 --check）結尾每次跑；`scripts/check_seo_docs.py` 擋索引跟頁面不一致。
- 2026-12-01 套用：145 個藥中 77 個改變（頁面寫「本地資料未記載」的照抄那句；空字串 20 個）。頁面沒有改。

## 作用機轉節錄防重複（2026-12-01）

用戶 2026-12-01 問「未來不會重複發生吧」：ethinylestradiol 那筆是複方仿單講複方療效的句子被當成本藥機轉，原因在程式，所以補程式防線並照同一規則全量更正。
- `scripts/build_mechanism_reviews.py`（另成一組，原規則不動，標記 WEAK_EXCERPT_2026_12_01）：`weak_excerpt` 判定節錄沒有本藥作用機轉內容（講複方「the combination of／fixed-dose combination／consists of」、只寫機轉不明而沒有機轉內容、「X and Y is …」複方當主詞而後文不再提本藥）；複方仿單路徑的句子也過這個判定；選到的美國仿單節錄是 weak 時，ChEMBL 有具體機轉（不是 Unknown）就改用 ChEMBL，沒有就照用仿單。`chembl_source` 在本體編號查不到機轉時依 parent_molecule_chembl_id 查同一成分的鹽類（例 doxylamine succinate、minocycline hydrochloride、abacavir sulfate），來源附 note 寫明鹽類。
- 既有紀錄照同一規則更正：weak 的美國仿單節錄 0 筆同 id 重發改用 ChEMBL（前版存 history；ChEMBL 也沒有具體機轉的 cantharidin、edaravone、pentosan polysulfate、pirfenidone 照留仿單原文）。
- 之前標 unresolvable、ChEMBL 依鹽類查得到的頁：1 頁、新紀錄 1 筆（待查項目標 resolved，resolution 寫明依鹽類補查；仿單不重查，2026-12-01 已查過）。作用機轉待查剩 unresolvable 1 項（美國仿單與 ChEMBL 本體、鹽類都沒有）。
- `scripts/apply_drug_reviews.py` 查核紀錄說明寫明「官方仿單或資料庫」的節錄（ChEMBL 來源不是仿單）。
- 驗證：apply --check 0、gate 通過、逐語言抽頁讀過成品；full_check.sh 通過。
- 2026-12-01 追加（用戶：「不能每次重產後都靠 AI 去驗證」）：改成全部由程式做，不需要人或 AI 讀過才放行。
  - gate（`scripts/check_seo_docs.py` 作用機轉那一項，函式 build_mechanism_reviews.gate_errors＋weak_record_errors）：已套用的作用機轉紀錄，美國仿單節錄沒有本藥機轉內容、又沒有 weak_kept（程式查過 ChEMBL 也沒有具體機轉）就擋。
  - `scripts/build_mechanism_reviews.py --fix-weak`：程式自動把這類節錄同 id 重發改用 ChEMBL（前版存 history），ChEMBL 也沒有就標 weak_kept 並寫明查過的日期；ChEMBL 連不上時不動、回報，gate 照擋。
  - `scripts/sync_notes_to_docs.py` 重寫頁面後自動跑 `auto_after_regen`（補「不可得」句的附出處紀錄＋fix_weak），再重套紀錄；查不到來源的頁照舊列待查。
  - 翻譯記憶：非英文站同語言同一段英文節錄，沿用本站與同層各站紀錄裡已有的翻譯；真的沒有的新節錄才列出待翻（這時頁面維持原句，gate 會擋，不會發布未翻譯的節錄）。
  - 測試：拿掉 riluzole 紀錄、頁面還原「不可得」原句（模擬重產）→ gate 擋 → 只跑 auto_after_regen → 程式自動判定仿單節錄 weak、改用 ChEMBL、沿用翻譯 → gate 通過；把 abacavir 紀錄換回舊的複方節錄 → weak_record_errors 擋下。
- 2026-12-02 補做（用戶：「為什麼又留下一個事情沒做」）：翻譯也改成程式做，不留給人。全新節錄沒有翻譯記憶時，`scripts/build_mechanism_reviews.py` 的 `auto_translate`（標記 AUTO_TRANSLATE_2026_12_02）用 claude CLI 依固定規則翻（不增不減；藥名、基因與受體符號、數字、單位、「[…]」照原文；附本站已核可的譯例），譯文先過 `translation_problems`（空白或沒翻、少數字、少字母數字符號、「[…]」數目、句尾標點跟原文不一致（泰文不比）、沒有本站文字、長度比例），沒過就帶問題重翻一次，再沒過不寫紀錄、頁面維持原句、gate 擋；`auto_after_regen`（sync_notes_to_docs.py 重寫後）與 `--fix-weak` 都會自動翻。claude CLI 不可用時照舊列出、gate 擋。
  - gate（作用機轉那一項，`translation_record_errors`）對所有已存的譯文跑同一支檢查。規則先用 30 站既有 8,037 筆譯文校準（希臘字母名與單一字母可在地化，如 alfa1、bêta2、ดี3；純縮寫可在地化，如 DNA→ADN；中日韓長度下限另訂），全部通過；再以少數字、少 CYP3A4、沒翻、沒有本站文字、空白的假譯文確認會擋。
  - 測試：ES 拿掉 riluzole 紀錄、頁面還原原句、停用翻譯記憶（模擬全新節錄）→ 只跑 auto_after_regen → 自動翻譯通過檢查、補上 ChEMBL 紀錄 → apply、gate 通過；之後還原原紀錄。程式檢查只擋可機械判定的錯，不判斷語意。

## 新聞關鍵字、同義詞與搜尋來源（2026-12-02）

用戶 2026-12-02 決定（TwTxGNN 試點後逐站推；規則與理由見 TwTxGNN/CLAUDE.md「新聞關鍵字的藥物連結：修誤連…」「新聞試點：擴大來源…」兩節）：
- 改前：keywords.json 669 個條目，在地詞只來自 synonyms.json（人工維護的少數常見病名），預測病名多半沒有在地說法；比對用子字串，適應症新聞頁不分預測與原適應症。
- `scripts/news_lang.py`：各站共用、依站名取設定。本站：語言 th、在地詞放在 keywords.json 的「th」鍵、Google News hl=th&gl=TH&ceid=TH:th、同義詞語言「Thai」。
- `scripts/news_links.py`：keywords.json 每次由 synonyms.json（人工）＋ data/news/synonyms_auto.json（預測病名在地同義詞）＋每個預測病名的英文標準名重建（不沿用舊條目）；related_drugs＝預測適應症對上（related_basis 記是哪個預測、等級）、original_drugs＝原適應症提到，分開列；癌症等大類詞與程式判為太寬的詞只連 L1–L4 預測；人工同義詞表的詞不做太寬判定（大類與亞型刻意列在一起）。
- `scripts/build_news_synonyms.py`：claude CLI 依固定規則給每個預測病名 0～4 個「Thai」說法（只給專指這個病的、罕見病沒有通行說法就不給），每個詞過程式檢查（本站文字、長度、不是泛稱、同一個詞不指兩個病、不跟人工表衝突，拼音文字不分大小寫）。2026-12-02：346 個預測病名全部處理，收 168 個病名、287 個詞，不收 26 個。
- `scripts/fetchers/google_search.py`：依 keywords.json 有預測藥物的在地詞每小時輪查 60 個（近 7 天、每詞最多 10 則），news-monitor 排程在 news_links.py 之後、process_news.py 之前跑；查到的新聞仍要被關鍵字比對到才上頁面。
- `scripts/process_news.py` 換成跟 Tw 相同的版本：適應症新聞頁分「預測適應症相關」與「原適應症提及」兩張卡、每則新聞一行「對應」依據（預測名與等級／原適應症／新聞提到本藥）、英文整詞比對、在地詞最長詞優先、全大寫短縮寫大小寫相符、沿用上次配對先以現行規則複核。
- gate（scripts/check_seo_docs.py）擋 keywords.json 跟重算不一致、同義詞沒過檢查或有預測病名還沒處理；母目錄 .claude/rebuild_search_index.py 寫完索引會自動補同義詞並重算。
- 量測（2026-12-02 本機：搜尋跑一輪 60 詞＋既有來源）：新聞 115 則、對到 38 則；新聞頁 藥物 21、適應症 8；關鍵字 361 個（有預測藥物 346、有原適應症藥物 21；太寬的詞 18 個）。新聞頁由每小時排程產生，本機產生的頁沒有提交。gate exit 0。
- 異常追蹤（2026-12-03 用戶決定「每個 repo 固定一個 issue」）：news-monitor.yml 最後一步 `scripts/news_health.py`（`if: always()`，不論前面成敗都跑）。異常＝本次有步驟失敗，或某個新聞來源（data/news/*.json 裡有 fetched_at 與筆數的檔，例如 google_rss、google_search、本站 *_news）連續 3 次排程收 0 則或沒更新（google_search 全部查詢失敗也算 0 則；單次 0 則可能剛好沒新聞，不算）。異常時重開本 repo 唯一的 `news-health` issue（標題「新聞排程異常追蹤（自動）」）並留言，同樣的異常不重複留言；恢復時留言並關閉。issue 不另開，歷次重開與留言就是反覆發生的紀錄；各來源連續次數存在 issue 內文的隱藏註解，不寫進 repo。google_search.py 連線失敗或回錯誤頁（feedparser 不丟例外）改算查詢失敗。
- 來源修正（2026-12-03，用戶要求檢查 CH、FR 的 google_rss 0 則與 Tw 的慈濟嘉義來源）：`scripts/process_news.py`（30 站同一份）以前只讀來源檔的 `news` 欄，存在 `articles`／`items`（Ca／Hk／Sg 是 `{"articles": {"all": [...]}}`）的來源（多站的 google_rss.json、Ca／Hk／Sg／Eu／Th 的在地新聞）一直沒被讀到；改由 `source_items()` 轉成統一格式（日期解析不了用來源檔 fetched_at），已是統一格式的不動。`scripts/fetchers/google_rss.py` 加 `parse_with_retry`（Google News 偶爾整次回空或錯誤頁，最多試 3 次、間隔 20 秒）。`scripts/news_health.py` 來源檔從 repo 移除後不再追蹤。

## 在地試驗表與程式產生的在地事實表（2026-12-25，30 站第一個試點站）

用戶 2026-12-25 決定：沒有在地仿單全文庫的那批站（量測見母 repo `.claude/LOCAL_SOURCES_20261225.md`：In、Th、Ph、Hk、Za、AR、CO、Uk、Sg、Kr、Br、My、Au、Jp、Tw、SA、DE）
差異化做兩樣——**在地試驗表**與**程式產生的在地事實表**；本站是試點站，跑通後再推其餘站。
共用程式放母 repo（`.claude/local_trials_lib.py`、`.claude/local_facts_table_lib.py`，已進 `sync_site_tools.py` 同步清單，
同步到 `tools/txgnn/.claude/`），**各站只放薄殼**（只有國別代碼、在地字樣、快照欄位、插入位置）。

### A. 在地試驗表 `## การทดลองทางคลินิกที่ขึ้นทะเบียนในประเทศไทย`

- 薄殼 `scripts/build_local_trials.py`。來源：ClinicalTrials.gov API v2，
  `AREA[LocationCountry]Thailand AND AREA[StudyType]INTERVENTIONAL AND AREA[InterventionName]"<monitor_inn>"`（每頁一次查詢，1 req/1.5 秒節流）。
- **只收至少一個試驗機構在泰國的試驗**，而且本藥確實是介入（藥名出現在標題或 interventions）。
  欄位：หมายเลขทะเบียน｜ชื่อการทดลอง｜ระยะ｜สถานะ｜จำนวนผู้เข้าร่วม｜**สถานที่วิจัยในประเทศไทย**｜ช่วงเวลา，
  每頁最多 12 列（依期別、收案數排序）。**試驗標題與機構名照登錄原文，不翻譯**；「本國試驗機構」是這張表的關鍵欄（30 站不會相同）。
  機構名之間用「 / 」分隔（不用「;」：CTG 的 facility 本身就含「;」，例「Department of Ophthalmology; Siriraj Hospital」）。
- 跟既有「## หลักฐานจากการทดลองทางคลินิก」**兩張都留**，回答不同問題：既有那張是「本藥 × 本頁預測適應症」（不分國別），
  這張是「本藥在本國有沒有登記試驗」；前言寫明差別。
- 索引 `docs/_data/local_trials_index.json`（每頁：查詢用藥名、NCT 清單、查詢日；空清單＝本國沒有試驗）進 git，gate 不連網也能驗。
  沒有試驗的頁不加區塊、也不列待查（「本國沒有試驗」是正常狀態）。
- 2026-12-25 全量（公開頁 145）：**有在地試驗的頁 112（表格共 536 列）、本國沒有試驗的頁 33**（112＋33＝145）。

### B. 程式產生的在地事實表 `## สรุปข้อเท็จจริงของทะเบียนตำรับยาในประเทศไทย`

- 薄殼 `scripts/build_local_facts_table.py`。**不需要任何新來源**：資料全部來自 `snapshots/th_licenses.json.gz` 的
  `drugs[<頁>].local`，由 `scripts/build_license_snapshot.py` 產生快照時依證據包 `thaifda.records`（只收 Thai FDA pertento 的紀錄、
  同一許可證號只算一次）數出來，所以建表與 gate 都不需要 data/，每週排程重建快照就跟著更新。
- 放的欄位（只放快照真的有的，不推測）：`dosage_form` รูปแบบยา（前 8 名＋其餘）、`legal_category` ประเภทยาตามกฎหมาย
  （ยาอันตราย／ยาควบคุมพิเศษ／ยาสามัญประจำบ้าน…，**泰國專有的法定藥品分類，別站沒有**）、`kind` ประเภทสูตร（ยาเดี่ยว／สูตรผสม）、
  `license_holder` ผู้รับอนุญาต（泰國公司名原文，前 5 名＋其餘）。分布只數**現行有效**的許可證。
  沒放：`manufacturer`、`approval_date`、`expiry_date`（pertento 紀錄幾乎全空，2026-12-25 量測）。
- 2026-12-25 全量：**有在地事實表的頁 138、沒有可列的在地事實 7**（alprazolam、diazepam、ketamine、lorazepam、mefloquine、morphine、ranitidine，
  現行有效許可證 0 張，概覽表狀態列已寫明），138＋7＝145。

### gate（`scripts/check_seo_docs.py` 最後兩項，程式擋、不靠人讀）

1. 試驗表每一列的 `country` 必須＝本站國別、而且要有本國試驗機構（**擋退化成跟別站一樣的全球試驗表**）
2. 試驗表內容＝依紀錄重算；3. 索引說有試驗卻沒有表／表跟索引的 NCT 清單不一致／索引說沒有試驗卻有表；4. 同頁兩個同名標題
5. 事實表內容＝依紀錄重算、紀錄的 local＝依快照重算、快照有事實卻沒有表；沒有快照／索引時只比頁面與紀錄
（另有 `--check-online`：重查 CTG 確認索引仍成立，不在 gate 裡、手動或排程跑）

每週許可證排程：`scripts/build_license_snapshot.py` 重建快照後會自動跑 `build_local_facts_table.py --refresh`，事實表跟著新快照重算，再由排程的 `apply_drug_reviews.py` 套回頁面；在地試驗表的索引不會自動重查，要定期（或資料有疑問時）手動跑 `build_local_trials.py`／`--check-online`。

資料更新後：`python3 scripts/build_local_trials.py`（重查 CTG）、`python3 scripts/build_local_facts_table.py --refresh`（依新快照重算）、
改字樣或欄位寫法後 `python3 scripts/build_local_trials.py --refresh`（不連網，依既有紀錄重算表格文字），最後都要跑 `scripts/apply_drug_reviews.py`。
