# 實證證據清單（Evidence List）— 第二章 第一節 吃播的發展與理論運用

- **版本：** `v1.1` — 第二輪依 HITL Gate 2 裁決修訂補證（2026-12-10）

## 基本資訊與檢索紀錄

- **論文工作題目：** 吃播怎麼播？如何看？軍人解讀吃播初探（依據 `PROJECT.md`）
- **目標章節小節：** 第二章「第一節 吃播的發展與理論運用」
  - **子構面（a）：** 吃播（mukbang）的起源、發展脈絡與媒介形式演變（`[EV-01]`）
  - **子構面（b）：** 吃播與飲食媒介化研究中所運用的核心理論框架——深度媒介化與再中介理論（`[EV-02]`、`[EV-02b]`、`[EV-02c]`）、補償性網路使用模型（CIUM）與壓力因應型態理論（`[EV-03]`、`[EV-03b]`、`[EV-03c]`）
- **對應核心研究問題（RQs）：**
  - **RQ1：** 吃播節目如何在時間流中，重新呈現共食的經驗？
  - **RQ2：** 現役軍人如何解讀自身觀看吃播的體驗？其觀看動機與一般民眾的態樣有何差異？
- **檢索日期：** 2026-12-10
- **檢索管線與授權註記：**
  - 初期呼叫常駐 `literature-workflow` MCP 伺服器工具 `search_paper_chunks` 時，所有英文查詢均異常回傳 `評分: nan`（固定由索引尾端倒序吐出非相關頁面）。
  - 經協調總監診斷確認 `01_papers/vector_embeddings.npz`（538×768 float32）本身無任何 NaN／Inf／零向量，異常僅限於常駐 MCP 行程；遂依協調總監授權改以本專案官方同源腳本 `scripts/literature_workflow_mcp.py query`（呼叫同一 `search_index_data` 函式與 `BAAI/bge-base-en-v1.5` 雙檔向量索引，預設回傳 `top_k = 3`）執行全部第一輪與第二輪檢索。
- **本次累計執行之核心英文學術查詢語句（Academic English Queries，皆為 `top_k = 3`）：**
  - **第一輪檢索（v1.0）：**
    1. `C:\Users\user\anaconda3\python.exe scripts/literature_workflow_mcp.py query "mukbang origin history South Korea AfreecaTV YouTube livestreaming evolution eating broadcast"`（產出 `[EV-01]`）
    2. `C:\Users\user\anaconda3\python.exe scripts/literature_workflow_mcp.py query "deep mediatization remediation food media digital culture theoretical framework"`（產出 `[EV-02]`）
    3. `C:\Users\user\anaconda3\python.exe scripts/literature_workflow_mcp.py query "mukbang theoretical framework compensatory internet use parasocial interaction digital commensality"`（產出 `[EV-03]`）
  - **第二輪補證檢索（v1.1，依 HITL Gate 2 選項 A 執行）：**
    4. `C:\Users\user\anaconda3\python.exe scripts/literature_workflow_mcp.py query "deep mediatization advanced stage mechanization electrification remediation digitalization waves"`（產出 `[EV-02b]`）
    5. `C:\Users\user\anaconda3\python.exe scripts/literature_workflow_mcp.py query "physical practices cooking driving cleaning communication intertwined media practices deep mediatization"`（產出 `[EV-02c]`）
    6. `C:\Users\user\anaconda3\python.exe scripts/literature_workflow_mcp.py query "CIUM Kardefelt-Winther vulnerable problematic mukbang watching addiction limitations speculative newspapers"`（產出 `[EV-03c]`）
    7. `C:\Users\user\anaconda3\python.exe scripts/literature_workflow_mcp.py query "problematic mukbang watching addiction compensatory internet use model CIUM Limitations and Conclusions somewhat speculative"`（產出 `[EV-03b]`）
    - *附註：第二輪另曾執行 3 次輔助聚焦查詢（分別含 `cognitive behavioral therapy scoping review`、`compensate unattained offline needs`、`recreational mukbang watching`／`salience mood modification`）以定位目標頁段，均未改寫索引或採用未回傳內容。*

---

## 精選實證與理論證據條目

### [EV-01] 吃播的韓國起源、平台演變（Afreeca TV 至 YouTube）與共食替代定位（導論背景綜述）

1. **作者 (年份)（APA 第七版引註標識）：** Kang et al. (2020)
   - 完整書目：Kang, E., Lee, J., Kim, K. H., & Yun, Y. H. (2020). The popularity of eating broadcast: Content analysis of "mukbang" YouTube videos, media coverage, and the health impact of "mukbang" on public. *Health Informatics Journal*, *26*(3), 2237–2248. https://doi.org/10.1177/1460458220901360
2. **檔案名稱：**
   - 檢索來源原文：`2020_Kang_The_popularity_of_eating_broadcast.md`
   - 核對閱讀卡片：`02_notes/cards/card_2020_Kang_Mukbang_Content_Analysis.md`
3. **章節或頁碼錨點：**
   - 檢索來源識別：`chunk_id: 2020_Kang_The_popularity_of_eating_broadcast_chunk_2` ｜ `relevance_score: 0.7944`（Query 1, Rank 1）
   - 頁碼與章節錨點：`section: Page 2`（PDF Page 2）／ 期刊原刊頁碼 `p. 2238`（`Introduction`）
4. **英文原文關鍵句（Verbatim Quote）：**
   > "Mukbang (eating broadcast) is a type of live online audiovisual broadcast in which a creator or host eats large amounts of foods. The word mukbang is a portmanteau of the Korean words for “eating” (meokneun) and “broadcast” (bangsong).1 Since the late 2000s, mukbang has become widely pop- ular in Korea with the increasing popularity of single broadcasting media.2 Mukbang primarily consists of content in which the creator eats alone or with someone and constantly communicates with the viewer. Previously, mukbang was produced and aired primarily on platforms such as Afreeca TV,3 which allows anyone to view live streams on various subjects. However, mukbang is currently attracting more viewers via YouTube. There are many reasons why mukbang has become popular,4,5 but loneliness may be a primary factor.6,7 Korea has a culture of eating together. When Koreans eat, they not only share a table, but also the same dishes.8,9 As the number of the single-person households increases and the genera- tional landscape changes in Korea, fewer people are eating with their families. In this generation, watching mukbang via online broadcasting is an alternative way to satisfy the yearning for com- munal eating. Based on YouTube comments, people are watching mukbang videos while eating their meals; in other words, many young Koreans consider mukbang as their new eating mate."
5. **繁體中文事實摘要：**
   - **原文事實統整：** 「吃播（mukbang）」一詞係由韓語「進食（meokneun）」與「廣播（bangsong）」合成，指創作者或主播在線上影音直播中食用大量食物、同時持續與觀眾互動的內容形式（創作者可獨自進食或與他人共食）。自 2000 年代末期起，吃播伴隨個人單一廣播媒體（single broadcasting media）的普及在韓國廣受歡迎；早期主要於可讓任何人觀看各類直播的 Afreeca TV 等平台製作與播映，其後則在 YouTube 上吸引更多觀眾。吃播興起的諸多因素中，孤獨感可能是主要原因：韓國原有同桌共享菜餚的共食文化，但隨著單人戶增加與世代結構變遷，與家人共餐的人數減少，透過線上觀看吃播遂成為滿足共食渴望的替代方式；導論並轉述依據 YouTube 留言所見現象指出，觀眾會在自身用餐時配看吃播影片，許多韓國年輕人將吃播視為新的「飯友（new eating mate）」。
   - **對本小節與 RQ 之對應關聯：** 直接支撐第二章第一節子構面（a）「吃播的起源、發展脈絡與媒介形式演變」，呈現吃播自韓國直播平台轉向 YouTube 之媒介演進，並為 **RQ1**（吃播如何重新呈現共食經驗）提供「共食文化替代與數位飯友」的歷史脈絡背景。
   - **版本與引用防誤註記：**
     - **來源性質與轉引限制（第二輪強化）：** 本段出自原刊 `p. 2238` 導論，其中上標編號 `1–3, 5–6` 屬非學術二手來源（維基百科、新聞媒體、官網與部落格），且段末 `"Based on YouTube comments..."` 在原文未附引註、亦**非** Kang 等人之一手實證分析（其研究方法並未分析 YouTube 留言）。撰稿時僅能將本段定位為**「導論背景綜述」**，切勿誤寫為 Kang 等人之實證研究發現。
     - **統計表防誤與格式註記：** 據卡片 `card_2020_Kang_Mukbang_Content_Analysis.md` 核對註記，該篇後文 `Table 1`（p. 2241）之 `Overeating` 平均觀看數存在疑似 Yes/No 數值倒置疑慮，惟本證據條目僅取自 `Introduction`（p. 2238），未涉及該表統計數據。原文引句逐字保留 PDF 轉檔之純斷行連字號（`pop- ular`、`genera- tional`、`com- munal` 正式引述應去連字號還原為 `popular`、`generational`、`communal`；`single-person` 屬固有複合詞應保留連字號）及上標參考文獻編號（`1`–`9`）。

---

### [EV-02] 深度媒介化對媒介化研究的分析挑戰：演算法、數據自動化處理與數位基礎設施

1. **作者 (年份)（APA 第七版引註標識）：** Hepp (2020)
   - 完整書目：Hepp, A. (2020). *Deep mediatization*. Routledge. https://doi.org/10.4324/9781351064903
2. **檔案名稱：**
   - 檢索來源原文：`2019_Hepp_Deep_Mediatization.pdf.md`
   - 核對閱讀卡片：`02_notes/cards/card_2020_Hepp_Deep_Mediatization.md`
3. **章節或頁碼錨點：**
   - 檢索來源識別：`chunk_id: 2019_Hepp_Deep_Mediatization.pdf_chunk_9` ｜ `relevance_score: 0.7813`（Query 2, Rank 3）
   - 頁碼與章節錨點：`section: Page 12`（PDF Page 12）／ 原書頁碼 `p. 6`（`Chapter 1: Introduction — From mediatization to deep mediatization`）
4. **英文原文關鍵句（Verbatim Quote）：**
   > "Deep mediatization presents a challenge to mediatization research as it must incorporate the analysis of algorithms, data and digital infra- structures. Investigating algorithms becomes necessary because in a state of deep mediatization facets of the mediated construction of the social world occur through automated data processing. The classifica- tion of data, for example, on certain consumer groups when shopping online or personal recommendations based on download histories must be analyzed in a different way compared to political discussions on talk shows, for example.6 Attention needs to be paid to the digital infrastructures that underpin contemporary media.7 As mediatization is a concept that sensitizes us to the more recent changes in digital media we must rethink its current research paths once again because we are forced to further integrate analytical con- cepts that address questions of algorithms, data and digital infra- structures."
5. **繁體中文事實摘要：**
   - **原文事實統整：** Hepp 指出，「深度媒介化（deep mediatization）」對既有媒介化研究構成挑戰，要求研究必須納入對演算法（algorithms）、數據（data）與數位基礎設施（digital infrastructures）的分析。之所以必須檢視演算法，是因為在深度媒介化狀態下，社會世界之中介建構（mediated construction of the social world）的諸多面向係透過自動化數據處理來完成；例如網購時針對特定消費族群的數據分類，或依據下載歷史生成的個人化推薦，必須以不同於談話節目中的政治討論之分析方式加以考察。同時，亦須重視支撐當代媒介的數位基礎設施。由於媒介化是一個促使研究者敏銳察覺近期數位媒介變遷的概念，當代研究必須重新思考既有研究路徑，進一步整合用以處理演算法、數據與數位基礎設施的分析概念。
   - **對本小節與 RQ 之對應關聯（第二輪收斂）：** 支撐第二章第一節子構面（b）「核心理論框架」之深度媒介化視角，將演算法推薦、自動化數據處理與數位基礎設施定位為吃播在當代數位平台流通與被觸及的**宏觀媒介環境脈絡**（背景理論視野）；須明確界定本研究之實證方法為影片時間流分析與 9 名現役軍官半結構式深度訪談（依據 `PROJECT.md`），**並不執行演算法或自動化數據處理之實證分析**，與日常飲食及觀看實踐的直接理論橋接則由 `[EV-02b]` 與 `[EV-02c]` 承接。
   - **版本與引用防誤註記：** 依卡片 `card_2020_Hepp_Deep_Mediatization.md` 核對，本地檔名雖依預登錄索引標為 `2019_Hepp_Deep_Mediatization.pdf.md`，惟版權頁明確載明正式出版年份為 **2020 年**，APA 文內引註須統一作 `Hepp (2020)`。此外，本機語料為 Routledge 22 頁出版商試閱本（僅完整收錄第 1 章導論原書 pp. 1–16），本條目摘自第 1 章實質理論論述段落（原書 p. 6），未逾越試閱本範圍；原文引句逐字保留 PDF 轉檔之純斷行連字號（`infra- structures`、`classifica- tion`、`con- cepts` 正式引述應去連字號還原）與章末註編號（`6`、`7`）。

---

### [EV-02b] 深度媒介化的正式定義與媒介化三波浪潮（機械化、電氣化［再中介］、數位化）

1. **作者 (年份)（APA 第七版引註標識）：** Hepp (2020)
   - 完整書目：Hepp, A. (2020). *Deep mediatization*. Routledge. https://doi.org/10.4324/9781351064903
2. **檔案名稱：**
   - 檢索來源原文：`2019_Hepp_Deep_Mediatization.pdf.md`
   - 核對閱讀卡片：`02_notes/cards/card_2020_Hepp_Deep_Mediatization.md`
3. **章節或頁碼錨點：**
   - 檢索來源識別：`chunk_id: 2019_Hepp_Deep_Mediatization.pdf_chunk_8` ｜ `relevance_score: 0.7663`（Query 4, Rank 1）
   - 頁碼與章節錨點：`section: Page 11`（PDF Page 11）／ 原書頁碼 `p. 5`（`Chapter 1: Introduction — From mediatization to deep mediatization`）
4. **英文原文關鍵句（Verbatim Quote）：**
   > "To emphasize, digitalization has seen us emerge into a new stage of mediatization which we can identify as deep mediatization. Deep mediatization is an advanced stage of the process in which all ele- ments of our social world are intricately related to digital media and their underlying infrastructures (Couldry & Hepp 2017: 7, 34). As previous research has shown, mediatization is not a linear process, it occurs in various ‘waves’ of fundamental change to the media envi- ronment. If we look at the past few hundred years, we can identify at least three primary waves of mediatization that have affected society in quite startling ways: mechanization, electrification and digitization. Mechanization refers to the changes in media practice and distri- bution engendered by mechanical processes typically exemplified by the invention of the printing press in the 1400s as well as more modern mechanical media such as the typewriters and cameras that came along in the 19th and 20th centuries. Electrification is concerned with the development of electronic media over the course of the 20th century; to a large extent, radio and television are the first things that come to mind, but we can also think about technologies such as the phonograph and the telephone. We can plainly see that, through pro- cesses of ‘remediation’ (Bolter & Grusin 2000), older technologies are refashioned into new ones; just as photography remediated painting, the electrical powered off-set printer, and eventually the photocopier, remediated Gutenberg’s press; the typewriter was refashioned into the electric typewriter and the computer keyboard, cinema into television and so on."
5. **繁體中文事實摘要：**
   - **原文事實統整：** Hepp 指出，數位化（digitalization）使社會進入可稱為「深度媒介化（deep mediatization）」的新階段，並援引 Couldry 與 Hepp (2017, pp. 7, 34) 將其正式界定為：「我們社會世界的所有要素皆與數位媒介及其底層基礎設施緊密相連的進階階段」。媒介化並非線性過程，而是以媒介環境發生根本變革的多重「浪潮（waves）」推進；回顧過去數百年，至少可辨識出機械化（mechanization，如 15 世紀印刷機及 19、20 世紀打字機與相機）、電氣化（electrification，如 20 世紀廣播、電視、留聲機與電話）與數位化（digitization）三大主要浪潮。在此歷程中，透過 Bolter 與 Grusin (2000) 所稱之「再中介（remediation）」過程，舊技術不斷被重塑為新技術（例如攝影再中介繪畫、電動膠印機與影印機再中介古騰堡印刷機、打字機重塑為電動打字機與電腦鍵盤、電影再中介為電視等）。
   - **對本小節與 RQ 之對應關聯：** 直接奠定第二章第一節子構面（b）中「媒介化、再中介與深度媒介化」的核心理論定義與歷史演進架構，可銜接 `[EV-01]` 所綜述吃播在數位媒介平台（Afreeca TV 至 YouTube）的發展脈絡，並為 **RQ1** 與 **RQ2** 所採行之媒介化概念框架提供正式學理定義。
   - **版本與引用防誤註記：** 出版年份以版權頁為準（`Hepp, 2020`，詳見 `[EV-02]`）；本條目出自 Routledge 22 頁試閱本第 1 章導論實質論述（原書 p. 5）。撰稿時須準確標示文內轉引之原始出處（Couldry & Hepp, 2017；Bolter & Grusin, 2000）。原文引句逐字保留 PDF 轉檔之純斷行連字號（`ele- ments`、`envi- ronment`、`distri- bution`、`pro- cesses` 正式引述應去連字號還原；`off-set` 為原文原有拼法）及原文同時使用 `digitalization` 與 `digitization` 之用詞差異。

---

### [EV-02c] 深度媒介化下之身體實踐（含烹飪等日常活動）與溝通實踐交織為媒介實踐

1. **作者 (年份)（APA 第七版引註標識）：** Hepp (2020)
   - 完整書目：Hepp, A. (2020). *Deep mediatization*. Routledge. https://doi.org/10.4324/9781351064903
2. **檔案名稱：**
   - 檢索來源原文：`2019_Hepp_Deep_Mediatization.pdf.md`
   - 核對閱讀卡片：`02_notes/cards/card_2020_Hepp_Deep_Mediatization.md`
3. **章節或頁碼錨點：**
   - 檢索來源識別：`chunk_id: 2019_Hepp_Deep_Mediatization.pdf_chunk_14` ｜ `relevance_score: 0.8189`（Query 5, Rank 1）
   - 頁碼與章節錨點：`section: Page 17`（PDF Page 17）／ 原書頁碼 `p. 11`（`Chapter 1: Introduction — Traditions and perspectives`）
4. **英文原文關鍵句（Verbatim Quote）：**
   > "As media saturate the vari- ous domains of society, they have also become part of the practices through which these social domains are constructed. Practices perhaps not considered media-related in the past are becoming media practices.13 In the office and the laboratory, at school and at university, with family or among friends, our current practices are characterized by the fact that we also conduct them with and through media. This foregrounds one particular situation that is revealed by deep mediatization; that practices involving physical activity – handiwork, cleaning, driving, cooking and so on – are closely interwoven with practices of commu- nication (Reichertz 2009: 118–220). When we do things together, we coordinate our actions and orientate our knowledge through communi- cation, and we project our goals through communicative means. With the entanglement of general social practices with media, the separation between communicative action and physical action becomes blurred. The analytically more interesting question is probably more one of how the two refer to each other – and physical practices become media practices as well."
5. **繁體中文事實摘要：**
   - **原文事實統整：** Hepp 指出，隨著媒介滲透至社會各個領域，媒介本身已成為建構這些社會領域的實踐之一部分，過去或許不被視為與媒介相關的日常實踐正轉化為「媒介實踐（media practices）」。無論是在辦公室、實驗室、學校、大學、家庭或朋友之間，當代實踐的特徵在於人們同時「伴隨並透過媒介（with and through media）」來進行活動。深度媒介化由此凸顯一種特定處境：援引 Reichertz (2009, pp. 118–220)，涉及身體活動的實踐——例如手工、清潔、駕駛、烹飪（cooking）等——已與溝通實踐緊密交織。當人們共同做事時，係透過溝通來協調行動、定向知識並投射目標；隨著一般社會實踐與媒介相互糾纏，溝通行動與身體行動之間的界線趨於模糊，分析上更關鍵的問題在於兩者如何相互參照，以及身體實踐如何同時轉化為媒介實踐。
   - **對本小節與 RQ 之對應關聯：** 直接橋接第二章第一節子構面（b）深度媒介化理論與本研究兩大核心研究問題：一方面為 **RQ1**（吃播節目如何在時間流中重新呈現共食經驗）提供「飲食／烹飪等身體活動與溝通實踐交織而轉化為媒介實踐」的直接理論支點；另一方面呼應 **RQ2**（現役軍人以媒介化概念框架分析觀看情境、經驗感受與累積意義），說明飲食與休閒等日常身體活動如何在當代被「伴隨並透過媒介」地展開。
   - **版本與引用防誤註記：** 出版年份以版權頁為準（`Hepp, 2020`，詳見 `[EV-02]`）；本條目出自 Routledge 22 頁試閱本第 1 章導論實質論述（原書 p. 11）。撰稿時須註明身體活動與溝通交織係轉引自 Reichertz (2009)；原文引句逐字保留 PDF 轉檔之純斷行連字號（`vari- ous`、`commu- nication`、`communi- cation` 正式引述應去連字號還原；`media-related` 屬固有複合詞應保留連字號）及章末註編號（`13`）。

---

### [EV-03] 一般線上活動心理研究之理論背景：補償性網路使用模型（CIUM）與因應型態理論（未設標題之導論段）

1. **作者 (年份)（APA 第七版引註標識）：** Kırcaburun, Harris, et al. (2021)
   - 完整書目：Kırcaburun, K., Harris, A., Calado, F., & Griffiths, M. D. (2021). The psychology of mukbang watching: A scoping review of the academic and non-academic literature. *International Journal of Mental Health and Addiction*, *19*(4), 1190–1213. https://doi.org/10.1007/s11469-019-00211-0
2. **檔案名稱：**
   - 檢索來源原文：`2020_Kırcaburun_The_Psychology_of_Mukbang_Watching_.md`
   - 核對閱讀卡片：`02_notes/cards/card_2021_Kircaburun_Psychology_of_Mukbang_Review.md`
3. **章節或頁碼錨點：**
   - 檢索來源識別：`chunk_id: 2020_Kırcaburun_The_Psychology_of_Mukbang_Watching__chunk_3` ｜ `relevance_score: 0.7815`（Query 3, Rank 3）
   - 頁碼與章節錨點：`section: Page 2`（PDF Page 2）／ 期刊原刊頁碼 `p. 1191`（未設標題之導論段）
4. **英文原文關鍵句（Verbatim Quote）：**
   > "Previous studies have applied several theoretical frameworks to investigate the use of different online applications. The compensatory internet use model (CIUM) (Kardefelt- Winther 2014) is one such model that attempted to explain psychological characteristics of engaging in online activity. According to the CIUM, it is posited that individuals use the internet in order to compensate unattained offline needs via specific online activities (Kardefelt-Winther 2014). Empirical literature has documented a wide range of compen- satory strategies that facilitate the use of different online activities. For instance, self- presentation, belongingness, social gratifications, recreation, and information are motives that have been associated with social media use (Chen 2015; Seidman 2013). Online gaming motivations include social reasons, escapism, competition, coping reasons, skill development, fantasy, and recreation (Ballabio et al. 2017; Demetrovics et al. 2011). Furthermore, online pornography consumers use the internet to compensate their needs for sexual arousal, physical pleasure, a sense of excitement, and avoiding uncomfortable emotions (Brown et al. 2017). However, for a minority of users, compensating different needs via online usage can lead to negative consequences (Kardefelt-Winther 2014). According to coping style theory, maladap- tive coping exacerbates negative emotions and mitigates positive emotions and wellbeing (Folkman and Lazarus 1988; Lazarus and Folkman 1984)."
5. **繁體中文事實摘要：**
   - **原文事實統整（第二輪脈絡校正）：** 本段出自 Kırcaburun, Harris, et al. (2021) 未設標題之導論段（原刊 `p. 1191`），**全段尚未提及吃播（mukbang）本體**，係綜述既往研究在探討各類「一般線上活動」時所運用的理論背景。文中首先介紹 Kardefelt-Winther (2014) 之「補償性網路使用模型（Compensatory Internet Use Model, CIUM）」，主張個體係透過特定線上活動使用網際網路，以補償線下現實生活中未獲滿足的需求。原文並轉引其他學者對一般線上應用之實證文獻舉例：社群媒體使用涉及自我呈現、歸屬感、社交滿足、休閒娛樂與資訊等動機（Chen, 2015；Seidman, 2013）；線上遊戲動機包含社交理由、逃避、競爭、因應動機（coping reasons）、技能發展、幻想與休閒娛樂（Ballabio et al., 2017；Demetrovics et al., 2011）；線上色情內容使用者則藉以補償性喚起、身體愉悅、刺激感與迴避不適情緒等需求（Brown et al., 2017）。然而，對少數使用者而言，透過線上使用來補償不同需求可能導致負面後果（Kardefelt-Winther, 2014）；依「因應型態理論（coping style theory）」，非適應性因應（maladaptive coping）會加劇負面情緒，並削弱正向情緒與幸福感（Folkman & Lazarus, 1988；Lazarus & Folkman, 1984）。
   - **對本小節與 RQ 之對應關聯：** 作為第二章第一節子構面（b）中 CIUM 與因應型態理論之一般性理論定義來源；惟撰稿時**必須搭配 `[EV-03b]` 與 `[EV-03c]`** 始能完整連結至吃播觀看本體及 **RQ2**（觀看動機、線下需求補償與矛盾／負面影響）。
   - **版本與引用防誤註記（第二輪強化）：**
     - **APA 第七版 §8.18 消歧與姓氏拼寫：** 因本機文獻庫並存兩篇 2021 年同刊（*IJMHA*, Vol. 19）之多作者論文且第二作者不同（`Harris` vs. `Yurdagül`），本篇須統一引註為 **`Kırcaburun, Harris, et al. (2021)`**；本地檔名沿用線上預刊年 `2020`（2020 年 1 月 6 日 Online First），正式編入卷期年份為 **2021 年**。本清單統一採用作者土耳其文原姓拼法 `Kırcaburun`（註：原刊 PDF 頁首英文排版作 `Kagan Kircaburun`）。
     - **次級轉引與斷行連字號區辨：** 本段所列社群媒體、遊戲與色情內容實證均為次級轉引，不屬於 Kırcaburun 等人之一手發現。原文引句逐字保留 PDF 轉檔格式，正式引述時須區分**固有複合詞**（`Kardefelt-Winther`、`self-presentation` 應去空白並保留連字號）與**純斷行連字號**（`compen- satory`、`maladap- tive` 應去連字號與空白還原為 `compensatory`、`maladaptive`）。

---

### [EV-03b] 補償性網路使用模型（CIUM）直接連結至吃播觀看與問題性吃播觀看（討論段理論推演）

1. **作者 (年份)（APA 第七版引註標識）：** Kırcaburun, Harris, et al. (2021)
   - 完整書目：Kırcaburun, K., Harris, A., Calado, F., & Griffiths, M. D. (2021). The psychology of mukbang watching: A scoping review of the academic and non-academic literature. *International Journal of Mental Health and Addiction*, *19*(4), 1190–1213. https://doi.org/10.1007/s11469-019-00211-0
2. **檔案名稱：**
   - 檢索來源原文：`2020_Kırcaburun_The_Psychology_of_Mukbang_Watching_.md`
   - 核對閱讀卡片：`02_notes/cards/card_2021_Kircaburun_Psychology_of_Mukbang_Review.md`
3. **章節或頁碼錨點：**
   - 檢索來源識別：`chunk_id: 2020_Kırcaburun_The_Psychology_of_Mukbang_Watching__chunk_20` ｜ `relevance_score: 0.8272`（Query 7, Rank 3）
   - 頁碼與章節錨點：`section: Page 19`（PDF Page 19）／ 期刊原刊頁碼 `p. 1208`（`Discussion`）
4. **英文原文關鍵句（Verbatim Quote）：**
   > "Indeed, obtaining social gratifications and compensating unattained offline social needs using a specific online activity could promote addictive use of that activity (Kardefelt-Winther 2014). For instance, meeting new individuals and socializ- ing via social media sites has been positively associated with problematic social media use (Kircaburun et al. 2018). Those who formed virtual friendships and relationships in gaming platforms have higher rates of online gaming addiction than those who did not (Kuss and Griffiths 2012b). Similarly, both forming intimate connections with mukbangers and con- structing social relationships with other mukbang viewers might promote repeated use of mukbang videos for social gratifications and, in turn, lead to problematic mukbang watching. Although the reviewed publications did not directly discuss or theorize about addictive mukbang watching, in addition to social uses of mukbang, there are several gratifications obtained from mukbang watching (e.g., sexual, entertainment, escapist, and vicarious eating) that could turn normal mukbang watching into problematic mukbang watching. For instance, those individuals who perceive mukbang as a sexual fantasy could become problematic mukbang viewers because fantasizing motives are strong predictors of addictive use of online sexual activities (Wéry and Billieux 2016). Using social media for entertainment has been positively associated with prob- lematic social media use (Kircaburun et al. 2018), which may indicate that those who can entertain themselves via watching mukbang could become problematic mukbang viewers. Escape is one of the key motivations that can turn some non-problematic activities such as gambling, gaming, and pornography use into problematic behaviours in attempts to create positive mood modification (Király et al. 2015; Kor et al. 2014; Wood and Griffiths 2007), indicating that those who successfully escape their unpleasant reality via watching mukbang could become problematic mukbang viewers. Finally, those who frequently diet and have different eating disorders may also become excessive mukbang watchers in an attempt to compensate actual eating via having the satisfaction of vicarious pleasure of eating by watching others binge eat."
5. **繁體中文事實摘要：**
   - **原文事實統整：** Kırcaburun, Harris, et al. (2021) 於討論段直接將 Kardefelt-Winther (2014) 之補償性網路使用視角（以特定線上活動獲取社交滿足並補償未獲滿足之線下社交需求）套用至吃播觀看。作者推論，與吃播主建立親密連結以及與其他吃播觀眾建立社會關係，皆可能促使觀眾為追求社交滿足而反覆觀看吃播影片，進而演變為問題性吃播觀看。作者同時坦言，所回顧之既有文獻並未直接討論或理論化吃播成癮；惟除社交使用之外，從觀看吃播中獲得的多種滿足（性、娛樂、逃避與替代性進食［vicarious eating］）亦可能使正常觀看轉化為問題性吃播觀看——例如為逃避不快現實並調節情緒而觀看者，或頻繁節食與具不同飲食失調者藉由觀看他人暴食獲得替代性進食愉悅，藉以補償實際進食，均可能成為過度觀看吃播者。
   - **對本小節與 RQ 之對應關聯：** 直接閉合 `[EV-03]` 與吃播本體之理論證據鏈，支撐第二章第一節子構面（b）中 CIUM 如何詮釋吃播觀看之多元補償動機（社交、娛樂、逃避、替代性進食）與過度使用風險，為 **RQ2**（分析軍人與一般民眾觀看動機態樣之異同，以及觀看體驗中的矛盾感受與潛在負面影響）提供直接文獻錨點。
   - **版本與引用防誤註記：**
     - **APA §8.18 消歧與出版年：** 統一標註 `Kırcaburun, Harris, et al. (2021)`（Online First 2020／正式卷期 2021，詳見 `[EV-03]`）。
     - **方法學邊界與性質提醒（核對卡片 `card_2021_Kircaburun_Psychology_of_Mukbang_Review.md`）：** 本段屬於範疇性回顧於 `Discussion` 之**理論類比與推論**（作者本人於同頁 `Limitations and Conclusions` 亦承認其回顧納入報紙文章且高度仰賴純理論論述，故部分討論具臆測性質［somewhat speculative］）。此外，該回顧在篩選階段排除了 124 篇非英文學術文獻、納入 20 篇英國全國性報紙與 13 篇學術文獻（摘要誤寫為 11 篇），並帶有行為成癮學門之病理化取向；撰稿引用時須清楚標示其推論性質與文化／方法邊界。
     - **斷行連字號說明：** 原文引句逐字保留 PDF 轉檔之純斷行連字號（`socializ- ing`、`con- structing`、`prob- lematic` 正式引述應去連字號還原）與固有複合詞（`Kardefelt-Winther`、`non-problematic` 應保留連字號）。

---

### [EV-03c] 吃播前導實證研究直接援引替代性進食補償與因應型態理論（Folkman & Lazarus, 1988）

1. **作者 (年份)（APA 第七版引註標識）：** Kırcaburun, Yurdagül, et al. (2021)
   - 完整書目：Kırcaburun, K., Yurdagül, C., Kuss, D., Emirtekin, E., & Griffiths, M. D. (2021). Problematic mukbang watching and its relationship to disordered eating and internet addiction: A pilot study among emerging adult mukbang watchers. *International Journal of Mental Health and Addiction*, *19*, 2160–2169. https://doi.org/10.1007/s11469-020-00309-w
2. **檔案名稱：**
   - 檢索來源原文：`2020_Kırcaburun_Problematic_Mukbang_Watching_and_It.md`
   - 核對閱讀卡片：`02_notes/cards/card_2021_Kircaburun_Problematic_Mukbang_Pilot.md`
3. **章節或頁碼錨點：**
   - 檢索來源識別：`chunk_id: 2020_Kırcaburun_Problematic_Mukbang_Watching_and_It_chunk_4` ｜ `relevance_score: 0.7514`（Query 6, Rank 3）
   - 頁碼與章節錨點：`section: Page 3`（PDF Page 3）／ 期刊原刊頁碼 `p. 2162`（未設標題之導論段）
4. **英文原文關鍵句（Verbatim Quote）：**
   > "As noted above, one of the prominent gratifications obtained from mukbang watching is “vicarious eating.” Watching mukbang enables viewers to satisfy their food cravings, experi- ence the feeling of binge eating themselves, and experiencing vicarious satiation via visual and audio stimulation from the mukbangers themselves (Choe 2019; Gillespie 2019), all of which could serve as compensation for acts that an individual avoids performing in real life and/or as a fulfillment of known experiences regarding the watched act by triggering specific memories (Brennan 2017). However, given that maladaptive coping exacerbates negative emotions and mitigates positive emotions and wellbeing (Folkman and Lazarus 1988), watching mukbang as a maladaptive coping strategy to deal with real-life eating urges may also result in adverse consequences."
5. **繁體中文事實摘要：**
   - **原文事實統整：** Kırcaburun, Yurdagül, et al. (2021) 在其吃播前導實證研究之導論中，直接將補償機制與因應型態理論（Folkman & Lazarus, 1988）連結至吃播觀看。文中指出，觀看吃播最突出的滿足之一是「替代性進食（vicarious eating）」：透過吃播主提供的視覺與聽覺刺激，觀眾得以滿足飲食渴望、體驗彷彿親自暴食的感受並獲得替代性飽足（Choe, 2019；Gillespie, 2019）；這些體驗可作為補償個體在現實生活中迴避執行的行為，及／或透過觸發特定記憶來重溫與所觀看行為相關的既有經驗（Brennan, 2017）。然而，鑑於非適應性因應會加劇負面情緒並削弱正向情緒與幸福感（Folkman & Lazarus, 1988），將觀看吃播作為處理現實飲食衝動的「非適應性因應策略（maladaptive coping strategy）」亦可能導致不良後果。
   - **對本小節與 RQ 之對應關聯：** 直接閉合因應型態理論（Folkman & Lazarus, 1988）及替代性進食補償與吃播本體的理論連結，補強第二章第一節子構面（b）「吃播研究中運用的核心理論框架」，並為 **RQ2**（依 `PROJECT.md` 探討軍人於勤務、休閒與人際脈絡下對觀看吃播之理解、動機差異、矛盾感受與潛在負面影響）提供直接理論依據。
   - **版本與引用防誤註記：**
     - **APA 第七版 §8.18 消歧與出版年：** 本篇須統一標註為 **`Kırcaburun, Yurdagül, et al. (2021)`**（與同卷之 `Kırcaburun, Harris, et al., 2021` 區隔）。本地檔名 `2020_Kırcaburun_Problematic_Mukbang_Watching_and_It.md` 係沿用線上預刊年份（2020 年 5 月 21 日 Online First），正式編入《*International Journal of Mental Health and Addiction*》第 19 卷（pp. 2160–2169）之出版年份為 **2021 年**；原刊 PDF 頁首英文排版署名作 `Kagan Kircaburun`，本清單統一保留土耳其文姓氏 `Kırcaburun`。
     - **研究設計與樣本邊界註記（核對卡片 `card_2021_Kircaburun_Problematic_Mukbang_Pilot.md`）：** 本篇實證部分為**橫斷面小樣本前導研究（$N = 140$ 名土耳其私立大學遠距課程新興成年吃播觀眾**，篩選門檻為過去 30 天至少觀看 1 次吃播），屬橫斷面自陳問卷設計而無法確立因果時序；且本證據條目摘自導論之理論推演段（轉引 Choe, 2019；Gillespie, 2019；Brennan, 2017；Folkman & Lazarus, 1988），撰稿時須明確區辨理論推演與後文實證檢定之界線。
     - **原文格式與斷行連字號說明：** 原文引句逐字保留 PDF 轉檔之純斷行連字號（`experi- ence` 正式引述應去連字號還原為 `experience`；`real-life` 屬固有複合詞應保留連字號）及原文既有語法（`and experiencing vicarious satiation`）。
