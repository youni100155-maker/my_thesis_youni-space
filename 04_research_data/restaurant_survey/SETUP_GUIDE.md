# 餐廳滿意度調查 — 線上問卷部署與資料分析手冊（SETUP_GUIDE.md）

本手冊說明如何將 **餐廳滿意度調查** 網頁部署到 **GitHub Pages**，並透過 **Google Apps Script** 將受訪者作答結果免費、即時、匿名寫入你自己的 **Google 試算表**。

## 產出檔案一覽

| 檔案 / 目錄 | 說明 |
| :--- | :--- |
| `04_research_data/restaurant_survey/index.html` | 響應式單檔線上問卷網頁（支援手機與電腦填答、即時進度條、草稿自動暫存、NA 選項與預覽模式） |
| `04_research_data/restaurant_survey/Code.gs` | Google Apps Script 後端接收器（貼入 Google 試算表使用，共 `12` 欄） |
| `04_research_data/restaurant_survey/SETUP_GUIDE.md` | 本部署指南與 Python `pandas` / SPSS 資料分析起始腳本 |
| `04_research_data/restaurant_survey/restaurant_survey_template.sav` | SPSS 空白變數架構檔（含 12 欄中文變數標籤、1–5 分值標籤與 `99 = NA` 遺漏值設定） |
| `04_research_data/restaurant_survey/csv_to_spss.py` | 一鍵將 Google 試算表下載的 CSV（或預覽 JSON）轉成完整 SPSS `.sav` 檔的 Python 轉換腳本 |

---

## 步驟一：建立 Google 試算表並部署 Apps Script（約 3 分鐘）

1. 前往 [Google 試算表](https://sheets.google.com/) 建立一份新試算表（例如命名為 `RESTAURANT_SAT_V1_原始資料`）。
2. 點選上方選單：**擴充功能 → Apps Script**。
3. 刪除編輯器預設程式碼，將 `04_research_data/restaurant_survey/Code.gs` **完整複製貼上**，按 `Ctrl + S` 儲存。
4. **建立表頭與欄位對照表：**
   - 上方函式選單選擇 **`setupSheets`**，點選 **執行**。
   - 首次執行會出現 Google 權限確認：點選 **審查權限 → 選擇你的帳號 → 左下角「進階」→「前往……（不安全）」→「允許」**（因屬個人自建腳本未上架商店，此為正常提示）。
   - 回到 Google 試算表即可看到自動建立好的 **`問卷原始資料`** 與 **`欄位對照表`** 兩個分頁。
5. **部署為網頁應用程式（Web App）：**
   - 點選右上角 **部署 → 新增部署作業** → 類型選 **網頁應用程式**。
   - **執行身分**：`我`（你的 Google 帳號）
   - **誰可以存取**：`所有人`（讓受訪者無需登入 Google 即可匿名送出問卷）
   - 點選 **部署**，複製產生的 **網頁應用程式網址**（結尾為 `/exec`）。
6. **健康檢查：** 直接用瀏覽器打開剛複製的 `/exec` 網址，看到 `{"status":"ok", "column_count":12, ...}` 即代表後端就緒！

> **日後修改 `Code.gs` 注意事項：** 修改程式碼後，請到「部署 → 管理部署作業 → 編輯（鉛筆圖示）→ 版本選『**建立新版本**』→ 部署」才會生效；若曾更動欄位數量，請先清空空白或測試中的 `問卷原始資料` 分頁再重新執行一次 `setupSheets`。

---

## 步驟二：將 Apps Script 網址填入 `index.html`

1. 開啟 `04_research_data/restaurant_survey/index.html`，搜尋 `GAS_WEB_APP_URL`。
2. 將佔位字串替換為步驟一複製的 `/exec` 網址：
   ```javascript
   const CONFIG = {
     SURVEY_CODE: "RESTAURANT_SAT_V1",
     SURVEY_TITLE: "餐廳滿意度調查",
     GAS_WEB_APP_URL: "https://script.google.com/macros/s/你的部署ID/exec",
     REQUIRE_PASSCODE: false,
     STORAGE_KEY: "restaurant_sat_v1_draft"
   };
   ```
3. （選配）若需防止外部無關人員誤填，可在 `Code.gs` 設定 `EXPECTED_PASSCODE`（例如 `"REST2026"`，記得建立新版本部署）並將 `index.html` 的 `REQUIRE_PASSCODE` 設為 `true`。

---

## 步驟三：Push 上 GitHub 並啟用 GitHub Pages

由於本問卷檔案集中存放於 `04_research_data/restaurant_survey/`，提供兩種 GitHub Pages 上線方式：

### 方式 A（推薦，網址簡短好分享）：複製一份到 `docs/index.html`
```bash
mkdir -p docs
cp 04_research_data/restaurant_survey/index.html docs/index.html
git add 04_research_data/restaurant_survey/ docs/index.html
git commit -m "Add restaurant satisfaction web survey"
git push origin main
```
- 進入 GitHub 儲存庫 → **Settings → Pages** → **Source** 選 **Deploy from a branch** → Branch 選 `main`、資料夾選 **`/docs`** → 點擊 **Save**。
- 上線網址：`https://<你的帳號>.github.io/<儲存庫名稱>/`

### 方式 B（直接以原路徑發布）：從根目錄發布
```bash
git add 04_research_data/restaurant_survey/
git commit -m "Add restaurant satisfaction web survey"
git push origin main
```
- 進入 GitHub 儲存庫 → **Settings → Pages** → Branch 選 `main`、資料夾選 **`/ (root)`** → 點擊 **Save**。
- 上線網址：`https://<你的帳號>.github.io/<儲存庫名稱>/04_research_data/restaurant_survey/`

---

## 步驟四：正式收件前試填與 Python (`pandas`) 資料分析範本

1. **雙裝置試填測試：** 正式發放前，請先雙擊本機開啟 `index.html` 預覽版面與驗證邏輯；填入正式 `/exec` 網址並上線後，務必用**電腦與手機**各試填一次，確認 Google 試算表有正確寫入數值、`NA` 與開放式文字，再刪除測試列。
2. **Python (`pandas`) 匯入與資料清理起始範例：**
   - 從 Google 試算表選擇「檔案 → 下載 → 逗號分隔值 (.csv)」，存為 `restaurant_survey_raw.csv`：

```python
import pandas as pd

# 自動將 "NA"（不清楚／不適用）視為遺漏值 NaN，避免拉低平均數
df = pd.read_csv("restaurant_survey_raw.csv", na_values=["NA"])

# 1. 檢視填答耗時分布，協助辨識極速亂填之無效樣本（例如低於 20 秒）
if "duration_seconds" in df.columns:
    print("填答耗時分布（秒）：\n", df["duration_seconds"].describe())

valid_df = df[df["duration_seconds"] >= 20].copy()
print("有效樣本數：", len(valid_df))

# 2. 四題滿意度量表（1–5 分，無反向題）描述性統計與整體滿意度均分
likert_cols = ["sat_food", "sat_hygiene", "sat_service", "sat_price"]
print("\n各題滿意度描述性統計（已排除 NA）：")
print(valid_df[likert_cols].describe().round(2))

# 計算各題 NA 比例
na_counts = df[likert_cols].isna().sum()
print("\n各題填選 NA（不清楚／不適用）次數：\n", na_counts)

# 計算每位受訪者的整體滿意度平均分（自動略過單題 NA）
valid_df["sat_overall_mean"] = valid_df[likert_cols].mean(axis=1)
print("\n整體滿意度平均：", round(valid_df["sat_overall_mean"].mean(), 2))

# 3. 檢視開放式質性回答（可供後續主題編碼）
open_cols = ["open_three_meals", "open_impressive_feature", "open_env_improvement"]
print("\n開放式回饋前 5 筆預覽：")
print(valid_df[open_cols].head())
```

### 3. SPSS (`.sav`) 使用與一鍵轉檔方式

- **直接使用空白架構檔：** 以 SPSS 開啟 `restaurant_survey_template.sav`，已預先建好全部 12 個變數、中文變數標籤、1–5 分值標籤，並將 `99` 設為使用者遺漏值（代表 `NA` 不清楚／不適用），可直接檢視「變數檢視」或手動輸入資料。
- **將收集到的 Google 試算表 CSV 轉成 `.sav`：** 從 Google 試算表下載 `restaurant_survey_raw.csv` 後，在終端機執行：
  ```bash
  python 04_research_data/restaurant_survey/csv_to_spss.py restaurant_survey_raw.csv -o restaurant_survey_data.sav
  ```
  腳本會自動將 `"NA"` 轉碼為 `99` 並標註為 SPSS 遺漏值，讓 SPSS 計算平均數與標準差時不會誤把 `NA` 納入計分。

---

## 附錄：問卷構面與欄位摘要（共 12 欄）

| # | 欄位代碼 (`key`) | 題目與選項說明 | 所屬構面 / 類別 | 資料型別 | 反向計分 |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | `server_received_at` | 伺服器收件時間 (Asia/Taipei) | Meta | Text | — |
| 2 | `submission_id` | 收執編號 | Meta | Text | — |
| 3 | `survey_code` | 問卷代碼（`RESTAURANT_SAT_V1`） | Meta | Text | — |
| 4 | `client_submitted_at` | 前端送出時間 (ISO) | Meta | Text | — |
| 5 | `duration_seconds` | 填答耗時（秒） | Meta | Number | — |
| 6 | `sat_food` | Q1. 餐廳的菜色是否令人滿意？（1～5 / NA） | Satisfaction_Likert | Number / NA | 否 |
| 7 | `sat_hygiene` | Q2. 餐廳的衛生環境是否令人滿意？（1～5 / NA） | Satisfaction_Likert | Number / NA | 否 |
| 8 | `sat_service` | Q3. 餐廳人員的服務態度是否令人滿意？（1～5 / NA） | Satisfaction_Likert | Number / NA | 否 |
| 9 | `sat_price` | Q4. 餐廳的價錢是否令人滿意？（1～5 / NA） | Satisfaction_Likert | Number / NA | 否 |
| 10 | `open_three_meals` | Q5. 將一日 3 餐的餐廳菜色做評比，哪一餐最好吃？哪一餐最不符合你的口味？ | Qualitative_Open | Text | — |
| 11 | `open_impressive_feature` | Q6. 你覺得這家餐廳有什麼令人印象深刻的特色？ | Qualitative_Open | Text | — |
| 12 | `open_env_improvement` | Q7. 餐廳環境還有哪些地方可以精進的？ | Qualitative_Open | Text | — |
