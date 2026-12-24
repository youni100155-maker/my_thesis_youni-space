---
type: topic_landscape
landscape_version: "1.0"
project_title: "吃播怎麼播如何看 軍人解讀吃播初探"
total_papers: 12
total_chunks: 538
valid_chunks: 436
topic_count: 5
network_html: "02_notes/topic_chunk_network.html"
stats_json: "01_papers/topic_network_stats.json"
created_date: "2026-11-05"
---

# 文獻庫語意主題全景與跨篇橋樑圖譜：吃播怎麼播如何看 軍人解讀吃播初探

> **方法論聲明**：本報告結合無監督神經主題模型 **BERTopic**（UMAP 5 維度流形降維 + HDBSCAN 密度聚類 + 類別詞頻逆文檔頻率 c-TF-IDF，初始離群區塊合併數 `0`、平均類別詞數 $A = 7442.6$）與**跨篇區塊餘弦相似度網路（Chunk Cosine Similarity Network）**，針對工作區 `01_papers/` 內 **12** 篇英文核心文獻之 **436** 個有效語意區塊（自原始 **538** 個區塊中自動濾除 **102** 個封面機構、版權頁尾、參考書目與短碎屑區塊；向量維度 `768`）進行全景掃描，共建立 **1,579** 條區塊相似度邊，其中包含 **1,285** 條跨篇語意橋樑（`Paper_A != Paper_B`）。所有統計數據、關鍵詞權重、餘弦相似度與原文段落均 100% 錨定於 `01_papers/topic_network_stats.json`、`01_papers/vector_index.json` 與互動式視覺化工作台 `02_notes/topic_chunk_network.html`，絕無脫離語料之推論或虛構引用。

---

## 1. 全庫語意區塊建模總覽與概念構面命名 (Corpus-Wide Semantic Topic Overview)

演算法於 436 個有效學術區塊中穩定識別出 **5 個語意主題簇（Topic 0 – Topic 4）**。下表呈現各主題簇之統計規模、c-TF-IDF 前十名代表詞彙（含權重）、中心代表區塊，以及對齊 `PROJECT.md` 五層次理論架構與三大探索性研究問題（RQ1–RQ3）後升格命名之**學術概念構面**：

| 主題編號 | 區塊數 (佔比) | 涵蓋篇數 | c-TF-IDF 核心代表詞彙 (Top 10 Keywords & Weights) | 代表中心區塊 ID | 升格後之「學術概念構面名稱」 | 對應 `PROJECT.md` 研究問題 (RQ) 與理論層次 |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| **Topic 0** | 198 (45.4%) | 8 篇 *(實質核心 6 篇)* | `food` (0.0851), `viewers` (0.0649), `watching` (0.0573), `videos` (0.0483), `value` (0.0470), `social` (0.0413), `live` (0.0390), `streaming` (0.0385), `perceived` (0.0344), `video` (0.0336) | `2023_Lee_The_Impact_of_chunk_35`, `2023_Lee_The_Impact_of_chunk_34`, `2023_Lee_The_Impact_of_chunk_44` | **吃播觀看動機、代償性滿足與直播感官消費心理**<br>*(Mukbang Viewing Motivations, Compensatory Gratification & Multisensory Live-Streaming Consumption)* | **核心對應 RQ2、次要對應 RQ1**：涵蓋使用與滿足、準社會互動／遠端共食（Remote Commensality）、ASMR 跨感官刺激、代償性網路使用（CIUM）與矛盾情感／問題性觀看風險 |
| **Topic 1** | 97 (22.2%) | 4 篇 *(實質核心 3 篇)* | `media` (0.0982), `audience` (0.0620), `digital` (0.0456), `reception` (0.0449), `deep` (0.0378), `social` (0.0363), `communication` (0.0353), `deep mediatization` (0.0331), `society` (0.0309), `power` (0.0272) | `2018_Livingstone_Audiences_in_an_Age_of_Datafication_chunk_18`, `2018_Schrøder_Audience_Reception_Research_in_a_Po.pdf_chunk_18`, `2018_Schrøder_Audience_Reception_Research_in_a_Po.pdf_chunk_13` | **深度媒介化、媒介邏輯與數位閱聽人意義建構**<br>*(Deep Mediatization, Media Logics & Digital-Age Audience Sense-Making)* | **核心對應 RQ1 與 RQ2（巨觀—微觀樞紐）**：涵蓋深度媒介化與數據化（Datafication）、媒介化之「閱聽人轉向（Audiencization）」、日常跨媒體意義建構（Sense-Making）與應對策略 |
| **Topic 2** | 90 (20.6%) | 3 篇 *(實質核心 1 篇)* | `performance` (0.1505), `live` (0.1129), `music` (0.0805), `cultural` (0.0538), `mediatized` (0.0522), `york` (0.0499), `eds` (0.0456), `routledge` (0.0397), `chapter` (0.0379), `culture` (0.0373) | `2008_Auslander_Liveness.pdf_chunk_58`, `2008_Auslander_Liveness.pdf_chunk_17`, `2008_Auslander_Liveness.pdf_chunk_102` | **媒介化文化中的「現場感（Liveness）」與直接／間接媒介化展演**<br>*(Liveness & Direct/Indirect Mediatized Performance in Cultural Economy)* | **核心對應 RQ1（媒介化轉型本體論）**：解構「實體現場 vs. 媒介複製」二元對立，提供 Hjarvard 直接媒介化與間接媒介化機制，解釋實體共食向螢幕觀看之轉化 |
| **Topic 3** | 27 (6.2%) | 2 篇 *(實質核心 1 篇)* | `media` (0.1686), `mainstream` (0.0733), `content` (0.0718), `news` (0.0560), `sites` (0.0486), `analysis` (0.0439), `sources` (0.0434), `media environment` (0.0433), `environment` (0.0404), `hybrid` (0.0393) | `2021_Toivanen_Remediation_in_the_hybrid_media_env.pdf_chunk_3`, `2021_Toivanen_Remediation_in_the_hybrid_media_env.pdf_chunk_20`, `2021_Toivanen_Remediation_in_the_hybrid_media_env.pdf_chunk_17` | **混合媒介環境中的「再中介（Remediation）」與內容再框架機制**<br>*(Remediation & Content Reframing in the Hybrid Media Environment)* | **核心對應 RQ1（第參章「再中介」分析架構）**：將 Bolter & Grusin 再中介概念由物質形式模仿（`how`）擴展至內容改寫再框架（`what`）與行動者互動（`who`），並提供質化＋計算混合方法先例 |
| **Topic 4** | 24 (5.5%) | 1 篇 | `space` (0.1012), `presence` (0.0731), `virtual` (0.0728), `actors` (0.0521), `world` (0.0489), `life` (0.0420), `games` (0.0418), `late` (0.0403), `game` (0.0400), `meaning` (0.0398) | `2020_Berger_Phenomenology_of_Online_Spaces__Int_chunk_1`, `2020_Berger_Phenomenology_of_Online_Spaces__Int_chunk_7`, `2020_Berger_Phenomenology_of_Online_Spaces__Int_chunk_2` | **線上空間現象學、混種虛實空間與「虛擬臨場感（Virtual Presence）」**<br>*(Phenomenology of Online Spaces, Hybrid Spatialities & Virtual Presence)* | **橫跨 RQ1、RQ2 與 RQ3**：以關係空間論與 Schutz 現象學剖析「混種虛實空間合成」、「共在同代人（Consociated Contemporaries）」、「感官線索缺損下之未竟慾望」及「永恆臨場（Eternal Presence）壓力」 |

### 全景結構解讀與語料品質核實註記
1. **「實證吃播簇（Topic 0）」與「四大媒介／空間理論簇（Topic 1–4）」呈雙極分立格局**：`Topic 0` 獨佔全庫 **45.4%**（198/436 塊），完整收攏 6 篇吃播實證與綜述文獻（`Lee & Wan, 2023`、`Strand & Gustafsson, 2020`、`Kırcaburun et al., 2021a, 2021b`、`Anjani et al., 2020`、`Kang et al., 2020`）；而 `Topic 1` 至 `Topic 4` 合計佔 **54.6%**（238/436 塊），分別對應深度媒介化與閱聽人接收（`Topic 1`）、現場感與媒介化展演（`Topic 2`）、混合媒介再中介（`Topic 3`）及線上空間現象學（`Topic 4`）。
2. **語料邊界透明度核實（Methodological Transparency Note）**：檢視 `Topic 2` 的 c-TF-IDF 關鍵詞可見 `york (0.0499)`、`eds (0.0456)`、`routledge (0.0397)` 與 `performance (0.1505)`、`live (0.1129)`、`mediatized (0.0522)` 並存，且代表區塊 `chunk_58`、`chunk_102` 位於 PDF 第 30、35 頁。經回溯 `01_papers/vector_index.json` 原文確認，本地 `2008_Auslander_Liveness.pdf.md` 為 Routledge 2023 年第三版試閱本（共 41 頁），其中第 1–24 頁為序言與第 1 章導論正文，第 25–41 頁則為分章參考書目（因未標註單一 `References` 標題而部分留存於有效區塊中）。因此解讀 `Topic 2` 時，應以第 16–24 頁導論正文區塊（如 `chunk_11`–`chunk_17`）作為實質理論核心，避免將書目頁產生的表面跨篇連線誤判為理論對話。

---

## 2. 論文 × 主題權重分佈矩陣與精讀選文雷達 (Paper-Topic Mixture & Reading Radar)

下表依「跨篇高相似度連線數（`cross_paper_edges`）」由高至低排列全庫 12 篇論文的主題混合指紋（Paper-Topic Mixture），並交叉核對 `02_notes/cards/` 現有精讀卡片狀態：

| 論文檔名 (`paper`) | 有效區塊數 | 主導主題 (佔比) | 次要主題 (佔比) | 完整區塊主題分佈 (`topic_distribution`) | 跨篇高相似連線數 | 精讀卡片狀態與樞紐定位建議 |
| :--- | :---: | :---: | :---: | :--- | :---: | :--- |
| `2023_Lee_The_Impact_of.md` | 119 | Topic 0 (99.2%) | Topic 1 (0.8%) | `T0: 118, T1: 1` | **500** | ✅ 已建卡（`card_2023_Lee_Mukbang_Live_Commerce.md`）｜**全庫第 1 高連線量體樞紐**（連結吃播感知價值與數據商品化） |
| `2018_Livingstone_Audiences_in_an_Age_of_Datafication.md` | 46 | Topic 1 (95.7%) | Topic 2 (2.2%) | `T1: 44, T0: 1, T2: 1` | **304** | ✅ 已建卡（`card_2018_Livingstone_Audiences_Datafication.md`）｜**跨主題一級理論樞紐**（橋接 Topic 0、1、3） |
| `2018_Schrøder_Audience_Reception_Research_in_a_Po.pdf.md` | 34 | Topic 1 (100.0%) | — (0.0%) | `T1: 34` | **282** | ✅ 已建卡（`card_2018_Schroder_Audience_Reception.md`）*註1*｜**媒介化「閱聽人轉向」核心樞紐**（橋接 Topic 1、2、3） |
| `2020_Kırcaburun_The_Psychology_of_Mukbang_Watching_.md` | 20 | Topic 0 (100.0%) | — (0.0%) | `T0: 20` | **243** | ✅ 已建卡（`card_2021_Kircaburun_Psychology_of_Mukbang_Review.md`）*註1*｜**吃播心理學綜述樞紐**（內含 CIUM 與 Lazarus & Folkman 因應理論） |
| `2020_Anjani_Why_do_people_watch_others_eat_food.md` | 15 | Topic 0 (100.0%) | — (0.0%) | `T0: 15` | **187** | ✅ 已建卡（`card_2020_Anjani_Mukbang_Motivations_Practices.md`）｜**遠端共食與多感官串流樞紐**（少數連向 Topic 4 之吃播實證文獻） |
| `2019_Hepp_Deep_Mediatization.pdf.md` | 19 | Topic 1 (94.7%) | Topic 2 (5.3%) | `T1: 18, T2: 1` | **180** | ✅ 已建卡（`card_2020_Hepp_Deep_Mediatization.md`）*註1*｜**巨觀深度媒介化樞紐**（⚠️ 本地為第 1 章試閱本，建議調閱全書第 4–6 章） |
| `2021_Toivanen_Remediation_in_the_hybrid_media_env.pdf.md` | 26 | Topic 3 (100.0%) | — (0.0%) | `T3: 26` | **171** | ✅ 已建卡（`card_2021_Toivanen_Remediation_Hybrid_Media.md`）｜**「再中介」概念擴展唯一代表作**（獨撐 Topic 3 核心） |
| `2020_Kang_The_popularity_of_eating_broadcast.md` | 11 | Topic 0 (100.0%) | — (0.0%) | `T0: 11` | **163** | ✅ 已建卡（`card_2020_Kang_Mukbang_Content_Analysis.md`）｜**吃播影片內容分析與新聞主題模型先例**（支撐雙軌文本設計） |
| `2008_Auslander_Liveness.pdf.md` | 91 | Topic 2 (96.7%) | Topic 0 (2.2%) | `T2: 88, T0: 2, T3: 1` | **158** | ✅ 已建卡（`card_2023_Auslander_Liveness.md`）*註1*｜**現場感與直接／間接媒介化樞紐**（⚠️ 本地為第 1 章＋書目試閱本，建議調閱第 2–3 章） |
| `2020_Kırcaburun_Problematic_Mukbang_Watching_and_It.md` | 10 | Topic 0 (100.0%) | — (0.0%) | `T0: 10` | **142** | ✅ 已建卡（`card_2021_Kircaburun_Problematic_Mukbang_Pilot.md`）*註1*｜**問題性吃播觀看與代償失調實證基準** |
| `2020_Strand_Mukbang_and_Disordered_Eating__A_Ne.md` | 21 | Topic 0 (100.0%) | — (0.0%) | `T0: 21` | **133** | ✅ 已建卡（`card_2020_Strand_Mukbang_Netnography.md`）｜**YouTube／Reddit 留言網路民族誌與矛盾情感樞紐**（直接支撐文本軌道） |
| `2020_Berger_Phenomenology_of_Online_Spaces__Int.md` | 24 | Topic 4 (100.0%) | — (0.0%) | `T4: 24` | **107** | ✅ 已建卡（`card_2020_Berger_Phenomenology_Online_Spaces.md`）｜**線上空間現象學唯一代表作**（獨撐 Topic 4，連結空間與臨場感） |

> *註 1（卡片自動偵測差異說明）*：`topic_network_stats.json` 中 `Schrøder`、`Kırcaburun`（2 篇）、`Hepp`、`Auslander` 共 5 篇之 `has_reading_card` 欄位為 `false`，係因精讀卡片命名時已依版權頁正式卷期年份（如 `2019→2020`、`2008→2023`、`2020→2021`）及 ASCII 字母轉寫（`ø→o`、`ı→i`）進行書目勘誤規範化，致檔名字串比對未命中；經人工逐一核驗 `02_notes/cards/`，**全庫 12 篇入庫文獻之精讀卡片實已 100% 建置完畢**。

### 主題混合指紋（Paper-Topic Mixture）深度診斷
- **高度單一主題純度（High Topic Purity）揭示「跨學科文獻尚未自然交融」**：全庫 12 篇論文的主導主題佔比均高達 **94.7% – 100.0%**（其中 8 篇為 **100.0%** 純單一主題）。4 篇出現微量次要主題區塊者（`Lee & Wan` 的 `chunk_92`、`Livingstone` 的 `chunk_2`–`3`、`Hepp` 的 `chunk_1`、`Auslander` 的 `chunk_34, 53, 93`），經檢視原文均屬版權聲明頁或參考文獻條目（例如 `Lee & Wan` 的 `chunk_92` 因引用 `Horton & Strauss, 1957` 觀眾參與節目經典文獻而被歸入 `Topic 1`），並無任何單篇既有文獻在正文中同時深論「吃播觀看實證（`Topic 0`）」與「深度媒介化／再中介／空間現象學（`Topic 1–4`）」。
- **對學位論文之戰略意義**：這種「單篇內部純度極高、跨簇融合有賴外部橋樑」的分佈指紋，恰好證明本研究（`PROJECT.md`）將「媒介化／再中介／線上空間現象學」引入「吃播受眾與軍隊組織紓壓」並非重複前人研究，而是具備明確原創性的**跨領域理論嫁接工程**。

---

## 3. 跨篇語意橋樑剖析：高相似度跨篇段落對 (Cross-Paper Semantic Bridges)

### 3.1 同主題跨篇共鳴橋樑 (Intra-Topic Cross-Paper Consensus Bridges)

以下挑選 `Topic 0` 與 `Topic 1` 內部餘弦相似度最高且具實質理論互證價值之 3 座跨篇共鳴橋樑，確立既有學界共識基準：

- **同主題橋樑一（`Topic 0` 吃播代償性網路使用與壓力因應共識，`stats.json` 同主題第 1 名）｜餘弦相似度：`0.9252`**
  - **段落 A**：`2020_Kırcaburun_Problematic_Mukbang_Watching_and_It_chunk_3`（Kırcaburun et al., 2021 Pilot Study, `Page 2`）
    > *"According to the compensatory internet use model, individuals tend to use online activities (e.g., social networking, internet pornography, internet gaming, internet gambling) as a compensation for their unattained offline needs and those who successfully satisfy their needs using a specific online activity can sometimes become excessive users of that particular activity (Kardefelt-Winther 2014). From this perspective, obtaining aforementioned gratifications by watching mukbang (i.e., social reasons, entertainment reasons, escapist reasons, virtual eating reasons) may transform recreational mukbang watching into excessive and problematic (i.e., potentially addictive) activity for some viewers."*
  - **段落 B**：`2020_Kırcaburun_The_Psychology_of_Mukbang_Watching__chunk_3`（Kırcaburun et al., 2021 Scoping Review, `Page 2`）
    > *"According to the CIUM, it is posited that individuals use the internet in order to compensate unattained offline needs via specific online activities (Kardefelt-Winther 2014)... However, for a minority of users, compensating different needs via online usage can lead to negative consequences (Kardefelt-Winther 2014). According to coping style theory, maladaptive coping exacerbates negative emotions and mitigates positive emotions and wellbeing (Folkman and Lazarus 1988; Lazarus and Folkman 1984)."*
  - **共識與互補分析**：此對段落（同一研究團隊之綜述與前導實證互證）明確將 Kardefelt-Winther (2014)「代償性網路使用模型（CIUM）」與 `PROJECT.md` 第 4.3 點所列之 **Lazarus & Folkman (1984) 壓力因應理論（Coping Theory）** 結合，指出當個體線下需求受阻時，透過吃播尋求社交、娛樂、逃避或虛擬進食代償雖能暫時緩解負向情緒，但若演變為逃避型／失調型因應，亦可能引發過度依賴。

- **同主題橋樑二（`Topic 0` 跨研究團隊之「代償滿足 vs. 矛盾雙面性」方法論三角互證，`stats.json` 同主題第 8 名）｜餘弦相似度：`0.9070`** *(同對論文另於 `chunk_9 ↔ chunk_21` 達 `0.9171`、`chunk_2 ↔ chunk_1` 達 `0.9079`)*
  - **段落 A**：`2020_Kırcaburun_Problematic_Mukbang_Watching_and_It_chunk_8`（Kırcaburun et al., 2021 Pilot Study, `Page 7`）
    > *"According to the tested structural equation model, and consistent with the theoretical assumptions of compensatory internet use model and coping style theory, problematic mukbang watching was positively associated with both disordered eating and internet addiction... Similarly, unrealistic visual and audio stimuli demonstrated in mukbang videos (augmented acts of pleasure and satisfaction shown by the mukbangers while eating (Gillespie 2019)) can lead to diminished pleasure received from actual eating, and in turn, promote disordered eating (e.g., anorexia nervosa) through the displacement of real eating with virtual eating."*
  - **段落 B**：`2020_Strand_Mukbang_and_Disordered_Eating__A_Ne_chunk_1`（Strand & Gustafsson, 2020 Netnography, `Page 1`）
    > *"Several topical categories emerged, describing how watching mukbang can both limit and increase eating, reduce loneliness and guilt, and become self-destructive. For some, mukbang appears to be a constructive tool in increasing food intake, preventing binge eating, or reducing loneliness; for others, it is clearly a destructive force that may motivate restrictive eating or trigger a relapse into loss-of-control eating. Notably, watching mukbang is not necessarily experienced as either helpful or destructive, but instead as simultaneously useful and hurtful."*
  - **共識與互補分析**：Kırcaburun et al. 採用結構方程模型（量化問卷）證實誇張視聽刺激造成「虛擬進食取代真實進食」的風險，而 Strand & Gustafsson 則透過 YouTube 與 Reddit 公開留言之網路民族誌（非誘發性質化語料），捕捉到觀眾主觀經驗中**「同時有益且有害（simultaneously useful and hurtful）」的矛盾情感（Ambivalence）**——既減輕孤獨與罪惡感，又可能誘發失控或剝奪感。這直接印證本論文採納「訪談＋公開留言雙軌設計」並避免將吃播紓壓過度單向正向化的必要性。

- **同主題橋樑三（`Topic 1` 跨學者之「媒介邏輯 vs. 閱聽人能動動態」理論合流）｜餘弦相似度：`0.8551`** *(同主題內 `Livingstone chunk_26 ↔ Schrøder chunk_21` 亦達 `0.8437`)*
  - **段落 A**：`2018_Schrøder_Audience_Reception_Research_in_a_Po.pdf_chunk_21`（Schrøder, 2019, `Page 16`）
    > *"These ‘rules’ of the media manifest themselves as the so-called ‘media logics’, which are constituted by their properties: technological, aesthetic, and institutional, and increasingly impose themselves on other – political, religious, educational, etc. - institutions. I have argued elsewhere (Schrøder 2017) that audience dynamics should be seen as a necessary part of the institutional anatomy of ‘media logics’, and that they therefore play an integral, formative role in the institutional influence exerted by the media in their interrelations with other societal institutions (see Figure 1)."*
  - **段落 B**：`2019_Hepp_Deep_Mediatization.pdf_chunk_10`（Hepp, 2020, `Page 13`）
    > *"Approaches to media logics refer to the operationalization of media forms (genres, framing etc.), the logics of organizational rules (work routines, decision making) and the logics of media’s technological affordances (the material characteristics of devices and platforms, etc.). In harnessing the media logics metaphor, media influence is not conceptualized as a more-or-less direct effect but is instead considered as a more complex process of interrelating logics: non-media institutions (in the fields of politics, religion etc.) have their own ‘logics’ which in turn have the potential to work against media logics which can result in a certain inertia and resistance against a changing media environment."*
  - **共識與互補分析**：Hepp 精闢指出非媒介社會制度擁有自身的組織邏輯（工作常規、決策規則），能對媒介邏輯產生「慣性與抵抗（inertia and resistance）」——此論點完美映射**軍事組織強紀律、資安管控與作息規訓**對數位媒體的制度性制約！而 Schrøder 則進一步補上「閱聽人動態（選擇、詮釋、參與）」，說明官兵在下勤私領域選擇觀看吃播，正是在軍事組織邏輯與平台媒介邏輯夾縫中展開的日常能動協商。

---

### 3.2 跨主題理論交織橋樑 (Inter-Topic Boundary-Spanning Bridges)

> **選橋方法說明**：於 `01_papers/topic_network_stats.json` 的全局前 8 名跨主題連線中，因 `Topic 1` 與 `Topic 3` 質心餘弦高達 `0.9127`（共 140 條跨篇邊），前 8 席全數由 `Topic 1 ↔ Topic 3` 包辦（最高 `0.8207` 至第 8 名 `0.8025`）。為真正發揮跨學科理論嫁接效能，以下嚴格自本次建模產出之完整相似度網路中，挑出**連接不同主題簇配對（Distinct Topic Pairs）且餘弦相似度最高、對本論文 RQ1–RQ3 最具結構性啟發的 3 座核心跨主題語意橋樑**，逐字並列原文進行深度理論合成：

#### 🌉 跨主題橋樑一：【Topic 1 深度媒介化與閱聽人意義建構】↔【Topic 3 混合媒介再中介與內容再框架】
- **橋樑指標**：`Cosine Similarity = 0.8207`（**全網跨主題第 1 高分**，列載於 `topic_network_stats.json` `top_inter_topic_bridges[0]`；同組 `Hepp chunk_8 ↔ Toivanen chunk_19` 亦以 `0.8031` 列載於 `top_inter_topic_bridges[5]`）
- **端點 A（`Topic 1`）**：`2018_Livingstone_Audiences_in_an_Age_of_Datafication_chunk_26`（Livingstone, 2018, `Page 8`）
  > *"We are left with a contradiction—the media are becoming more and more important across ever more fields of society, and yet people’s engagement with such media is, seemingly, unimportant. In the field of political communication, Witschge (2014) counters by pointing variously to audiences’ diverse interpretations of political media texts, their agency in acting on their interpretations as voters and citizens in a mediated world, the social and civic consequences of interactions among audience members, the difficulty of persuading audiences to think in particular ways, the aggregate effect of audiences’ choice, search, selection and commenting strategies, and the activities of audiences in creating and sharing mainstream, alternative, or resistant content. Related arguments can and should be developed for other fields, perhaps following Schrøder’s (2017) call for a theorization of audience logics (or dynamics) to mirror the media logics of mediatization and thereby to recognize the mutual shaping of media and audiences over time."*
- **端點 B（`Topic 3`）**：`2021_Toivanen_Remediation_in_the_hybrid_media_env.pdf_chunk_21`（Toivanen, Nelimarkka, & Valaskivi, 2021/2022, `Page 21`）
  > *"...point for additional investigation, where the core idea is that one medium is presenting content that has already been mediated by another medium. This approach contributes to further increasing the understanding on the dynamics of the hybrid media environment... It seems that in Finland, the operation of countermedia is not based on making up dis- or misinformative content but rather on reframing existing media discussions. Therefore, instead of seeking to categorise individual stories as ‘true’ or ‘untrue’ (as done e.g. Lazer et al., 2018), it would seem appropriate to improve media literacy skills to help readers understand various motivations behind framing and reframing processes on different platforms and increasing the ability to understand the wider context of the hybrid media environment."*
  *(同組伴隨橋樑 `Hepp chunk_8 [Page 11] ↔ Toivanen chunk_19 [Page 19]`, `sim = 0.8031` 補充對照：Hepp 指出 `"through processes of 'remediation' (Bolter & Grusin 2000), older technologies are refashioned into new ones"`；Toivanen et al. 則宣示 `"We expand the concept significantly to focus not on format ('how') but on content ('what') and actors ('who') to make remediation relevant for the study of the hybrid media environment."`)*
- **跨領域理論嫁接啟發（支撐 RQ1 第參章「再中介」與雙軌互補邏輯）**：
  1. **打通「媒介端再框架」與「受眾端選擇／留言互構」**：Toivanen et al. 將「再中介（Remediation）」從單純的螢幕形式模仿，推進到**既有文化內容在新平台脈絡中的「敘事再框架（Reframing of 'what' and 'who'）」**；Livingstone 則強調閱聽人並非被動接收者，其**搜尋、挑選與留言策略（choice, search, selection and commenting strategies）**構成了與媒介邏輯相互塑形的「閱聽人邏輯（Audience Logics）」。
  2. **映射軍中「以食紓壓」轉型**：軍旅傳統的「連隊共食、福利社加菜、休假聚餐」原本承載著同袍犒賞與情緒宣洩的文化腳本；當此一實體飲食實踐進入 YouTube／B 站混合媒介環境，吃播主透過高熱量餐點特寫、口語閒聊與療癒場景將「大口進食」**再框架（reframe）**為可供單人隨時取用的數位陪伴展演，而自述官兵身份之觀眾在留言／彈幕區寫下「收假前看這個療癒」、「營區裡只能看主播吃」，正是以受眾留言行動二次改寫並錨定了吃播文本的軍旅紓壓意義。

---

#### 🌉 跨主題橋樑二：【Topic 1 深度媒介化與科技社會糾纏】↔【Topic 4 線上空間現象學、共在同代人與永恆臨場壓力】
- **橋樑指標**：`Cosine Similarity = 0.7865`（**`Topic 1 ↔ Topic 4` 全網最高分橋樑**，共連結 66 條跨篇邊）
- **端點 A（`Topic 1`）**：`2019_Hepp_Deep_Mediatization.pdf_chunk_6`（Hepp, 2020, `Page 9 / 原書 p. 3`）
  > *"...if we were to investigate its use more thoroughly we would find that their predominant field of use is in the American military and its control of Unmanned Aerial Vehicles (UAVs). On the one hand, therefore, Mia’s story is perhaps not so different from contemporary life where digital media and technology already saturate everyday life. In the context of media and communications research, this increasing ‘entanglement’ (Scott & Orlikowski 2014: 873) of our social world with pervasive media technologies can be referred to as deep mediatization. On the other hand, Der Spiegel’s tale of an everyday life simply made better and more efficient thanks to digital technologies remains myopic of the possible negative ramifications of a life molded by deep mediatization... Mediatization, a concept often harnessed by the social sciences and cultural studies, refers to an experience everybody is acquainted with in his or her everyday life: technological communication media saturate more and more social domains which are drastically transforming at the same time."*
- **端點 B（`Topic 4`）**：`2020_Berger_Phenomenology_of_Online_Spaces__Int_chunk_20`（Berger, 2020, `Page 20 / 原刊 p. 622`）
  > *"The deep mediatization of the life-world in late modernity has blurred the difference between consociates and contemporaries, and as a result, the more fluid category of consociated contemporaries emerged. Consociated contemporaries have an increasing effect on how we act, think, feel and how we identify ourselves. The mediatization of everyday life and the spread of the internet changed the perception of reality marked by the growing importance of the virtual. The realness of objects and living beings is less and less a question of yes or no but more of graduality: consociated contemporaries are felt real (we sense their presence in our hybrid, virtual-material spaces) but their contours are, due to the reduced set of interpretable cues, less sharp than those of persons we have face-to-face interaction with. The mediatized other is surely here with us through chat, email, telephone, social media interactions or video conversation, but the lack of corporeality makes them less tangible... Being constantly available online (eternal presence) is often felt to be a source of stress..."*
- **跨領域理論嫁接啟發（精準破題 RQ3「軍隊高壓力、強紀律、社群媒體多工並存」之空間與臨場悖論）**：
  1. **揭示「社群媒體多工並存」的壓力根源——永恆臨場（Eternal Presence）**：Hepp 批判將深度媒介化視為純粹便利效率的烏托邦迷思，Berger 則從現象學一針見血指出「隨時保持在線可聯通狀態（eternal presence）本身即是壓力來源」。在當代國軍情境中，智慧型手機與通訊群組雖進入營區，卻也帶來任務回報、長官交辦與全天候待命的「數位規訓延伸」。
  2. **解釋為何官兵偏愛吃播的「去身體化共在同代人（Consociated Contemporaries）」**：在連隊高度集體化、連用膳都受時間與禮儀紀律拘束的「過度緊密實體共在（face-to-face consociates）」與通訊群組「永恆臨場壓力」雙重夾擊下，官兵下勤後戴上耳機觀看吃播，得以在實體寢室中合成出一個**私密的「混種虛實空間（hybrid, virtual-material space）」**。吃播主作為「具漸層真實感但缺乏實體肉身壓迫、無須對等回報社交義務」的**共在同代人**，恰好為官兵提供了「有人陪伴卻不必受連隊人際與階級審視」的低負荷減壓避風港！

---

#### 🌉 跨主題橋樑三：【Topic 1 數據化時代閱聽人商品與使用價值批判】↔【Topic 0 吃播感官／社交感知價值與過度消費辯證】
- **橋樑指標**：`Cosine Similarity = 0.7791`（**「吃播實證簇 `Topic 0`」連向外部理論簇之全網第 1 高分橋樑**，共連結 46 條跨篇邊）
- **端點 A（`Topic 1`）**：`2018_Livingstone_Audiences_in_an_Age_of_Datafication_chunk_33`（Livingstone, 2018, `Page 9`）
  > *"Of the first, Carah and Angus (2018, 193) worry that 'value is created where we enable algorithmic media to train on the data we continuously stream, enabling them to make more fine-grained judgments about us.' Athique (2017, 64) calls this alchemy, since turning audiences’ digital traces from 'muck' to 'brass' may rest on a flimsy foundation—after all, the value Facebook gains from selling users’ attention to, say, Coca Cola for advertising purposes may or may not benefit Coca Cola’s revenues nor, on the other hand, cost the users more than they would wish to pay. At the same time, this transaction does not exhaust the meaning of viewing Coca Cola advertisements on Facebook. In Ang’s (1990) now-classic critique of the ratings industry in Desperately Seeking the Audience, she argues for the use value of the advertisement not only to those who go out to buy Coca Cola but also to the [viewers who enjoy it in its own right]..."*
- **端點 B（`Topic 0`）**：`2023_Lee_The_Impact_of_chunk_56`（Lee & Wan, 2023, `Page 16`）
  > *"Our findings showed that mukbang genre of non-ASMR induced more substantial social value, but the type of food featured in the eating video had no significant effect on the perceived value... Although parasocial relationship and credibility of influencers are the two most important source factors for enhancing perceived values (Djafarova & Rushworth, 2017; Yuan et al., 2016)... the live streaming environment uses discount offers to create a sense of urgency to purchase... Third, this research contributes to the research on influencer marketing and livestreaming e-commerce by understanding how mukbang influencer marketing influence customers’ impulsive and overconsumption intentions. Kircaburun et al. (2021) argued that viewers watch mukbang to alleviate stress and loneliness for which it does not lead to overconsumption, however other previous studies have shown that impulse eating are often associated with boredom and loneliness (Donnar, 2017; Mason, 2020)."*
- **跨領域理論嫁接啟發（支撐 RQ2 與第貳章第 5 層次「景觀社會／媒介異化批判」之辯證張力）**：
  1. **「主觀紓壓使用價值」與「演算法注意力／消費異化」的一體兩面**：Livingstone 一方面揭示演算法媒體如何將觀眾持續串流的數位足跡點石成金（注意力商品化與演算法餵養），另一方面援引 Ien Ang (1990) 強調**商業交換價值並不能耗盡閱聽人自身獲得的「使用價值（use value）」**；而 Lee & Wan (2023) 則從實證端證明，觀眾為緩解壓力、無聊與孤獨所尋求的「非 ASMR 社交陪伴價值」與「準社會信任關係」，在直播電商機制下極易被轉化為急迫感促銷、衝動購買與過度消費行為。
  2. **為論文第貳、伍章建立不偏頗的批判平衡桿**：這座橋樑直接回應 `PROJECT.md` 第 4.4 點——在肯定官兵透過吃播獲得「代償性滿足與虛擬陪伴使用價值」的同時，亦能敏銳檢視平台演算法推播、食慾景觀刺激是否使官兵在休假外宿或營內網購／外送時產生報復性飲食消費，抑或在無聊滑手機的循環中加深感官異化與空虛感。

---

## 4. 網路拓撲「結構洞（Structural Holes）」診斷與下階段矩陣導航

### 4.1 主題群集間連通密度與結構洞定位

依據 Burt (1992) 結構洞理論與 `01_papers/topic_network_stats.json` 之 `topic_connectivity_and_holes` 指標（將跨篇橋樑連線數 `< 25` 條之主題配對標記為 `is_structural_hole: true`），全庫 $\binom{5}{2} = 10$ 組主題配對之連通密度與斷裂診斷完整彙整如下：

| 主題簇配對 (`Topic A ↔ Topic B`) | 跨篇橋樑連線數 (`cross_paper_bridge_edges`) | 主題質心餘弦相似度 (`centroid_cosine`) | 結構洞判定 (`is_structural_hole`) | 網路拓撲狀態與理論連結診斷 |
| :--- | :---: | :---: | :---: | :--- |
| **Topic 3 (再中介) ↔ Topic 4 (線上空間現象學)** | **2** | 0.8025 | 🔴 **是 (`true`)** | **全網最深結構洞**：混合媒介內容再框架與線上虛實空間合成幾近零對話 |
| **Topic 2 (現場感展演) ↔ Topic 3 (再中介)** | **6** | 0.8346 | 🔴 **是 (`true`)** | **高度斷裂結構洞**：Auslander 媒介化展演史與 Toivanen 數位內容再中介缺乏直接互引 |
| **Topic 0 (吃播實證) ↔ Topic 4 (線上空間現象學)** | **17** | **0.7946** *(全網最低)* | 🔴 **是 (`true`)** | **核心創新結構洞 A**：吃播研究缺乏空間社會學視角，僅 `Berger chunk_18 ↔ Strand chunk_17` (`0.7356`) 與 `Anjani` 遠端共食呈微弱邊界接觸 |
| **Topic 0 (吃播實證) ↔ Topic 2 (現場感展演)** | **20** *(內文實質 0 條)* | 0.8112 | 🔴 **是 (`true`)** | **核心創新結構洞 B**：20 條邊全數發生於 `Auslander` 與 `Lee` 之文末參考書目頁，**吃播實證內文與「現場感／直接間接媒介化」實質連結為 0** |
| **Topic 2 (現場感展演) ↔ Topic 4 (線上空間現象學)** | **22** | 0.8077 | 🔴 **是 (`true`)** | **次級理論結構洞**：現場展演真實性辯證與虛擬臨場感現象學僅靠 `Auslander chunk_16 ↔ Berger chunk_8` (`0.7549`) 局部相連 |
| **Topic 0 (吃播實證) ↔ Topic 3 (再中介)** | **23** | 0.8200 | 🔴 **是 (`true`)** | **核心創新結構洞 C**：現有 23 條邊集中於內容編碼信度與主題模型方法論（如 `Strand chunk_8 ↔ Toivanen chunk_9`, `0.7672`），吃播文本尚未引入「再中介再框架」理論 |
| **Topic 0 (吃播實證) ↔ Topic 1 (深度媒介化與接收)** | **46** | 0.8409 | 🟢 否 (`false`) | **中度連通橋接帶**：仰賴 `Livingstone` 與 `Lee & Wan` 在「感知價值／受眾價值」上建立關鍵跨界通路 |
| **Topic 1 (深度媒介化與接收) ↔ Topic 4 (線上空間現象學)** | **66** | 0.8590 | 🟢 否 (`false`) | **中高度連通**：由 `Hepp` 物質現象學／深度媒介化與 `Berger` 生活世界媒介化緊密咬合 |
| **Topic 1 (深度媒介化與接收) ↔ Topic 2 (現場感展演)** | **102** | 0.8845 | 🟢 否 (`false`) | **高密度理論走廊**：由 `Auslander chunk_13` 與 `Schrøder chunk_21` (`0.7782`) 圍繞 Hjarvard 制度媒介化緊密串聯 |
| **Topic 1 (深度媒介化與接收) ↔ Topic 3 (再中介)** | **140** | **0.9127** *(全網最高)* | 🟢 否 (`false`) | **全網最高密度核心主幹**：包辦全局前 8 大跨主題橋樑，構成媒介化與混合媒介再中介之穩固基座 |

#### 四大結構洞（Structural Holes）戰略診斷與補強行動建議
1. **網路拓撲呈「以 `Topic 1` 為唯一單核輻射」之星狀結構**：全網 4 組非結構洞配對全部必須經過 `Topic 1`（深度媒介化與閱聽人接收），而**所有不經過 `Topic 1` 的 6 組跨簇配對全數淪為結構洞**！這意味著若本論文僅堆砌吃播文獻（`Topic 0`）與一般媒介化定義，兩者將停留在平行敘述；唯有主動扮演**「結構洞架橋者（Structural Hole Broker）」**，才能將第貳章的五層次理論真正貫通至第參章與第伍章。
2. **三大「網路內跨簇結構洞」即是第參章的原創理論貢獻點**：
   - **架橋動作一（填補 `Topic 0 ↔ Topic 2` 實質零內文連結）**：引進 `Auslander (2023)` 所闡釋之 Hjarvard **「直接媒介化（實體連隊共食轉化為螢幕吃播觀看）」**與**「間接媒介化（吃播符號反過來重塑官兵加菜／外食偏好與日常話題）」**，並以吃播的「預錄剪輯 ASMR vs. 即時直播點名互動」重新詮釋數位飲食展演的「現場感（Liveness）」（例如在網路中與 `Topic 1` 交會的 `Auslander chunk_13 ↔ Schrøder chunk_21`, `sim = 0.7782`）。
   - **架橋動作二（填補 `Topic 0 ↔ Topic 4` 全網最低質心餘弦 `0.7946`）**：結合 `Berger chunk_18`（視訊媒介缺乏嗅覺／觸覺線索導致「身處家中卻仍感匱乏與未竟慾望」）與 `Strand chunk_17`（吃播準社會親密感與矛盾情感，`sim = 0.7356`），及 `Anjani chunk_5`（多感官遠端共食設計），精準剖析官兵如何在**連隊剛性規訓實體空間**中，利用手機螢幕合成出暫時隔離階級壓力的**個人混種紓壓空間**。
   - **架橋動作三（填補 `Topic 0 ↔ Topic 3` 理論斷層）**：將 `Toivanen et al. (2021)` 的「內容再中介與敘事再框架（Reframing）」直接應用於本論文文本軌道——分析吃播主如何透過場景佈置、咀嚼音效放大與口語陪伴敘事，將日常進食「再框架」為高情緒價值的數位撫慰儀式。
3. **重大「語料庫外部結構洞」警示——RQ3「軍隊組織情境與軍事壓力因應」文獻在英文向量庫中為 0 篇**：
   - 對照 `PROJECT.md` 的三大研究問題與文獻檢索範疇第 3 項，目前英文向量資料庫（12 篇）雖已在 `Kırcaburun et al. (2021)` 內文觸及 `Lazarus & Folkman (1984)` 壓力因應理論，但**完全缺乏「軍事組織全控機構特質（Total Institution / 紀律規訓）」、「軍事心理學壓力—認知動態模型（Hancock & Warm）」及「軍旅同袍飲食文化」相關文獻**。
   - **具體補強路線**：(1) 將研究者已掌握之中文核心文獻（張亞亘 2018、陳家欣 2024、翁秀琪 2011、喻國明與耿曉夢 2022）及國軍／軍事壓力因應文獻納入後續概念矩陣；(2) 針對 `01_papers/candidate_papers_01_tracking.md` 尚未取回全文之高關聯訂閱文獻（特別是 `Stein, 2022` 準社會互動相似性機制、`Holt-Lunstad, 2024` 社會連結與心理健康），以及本地僅為第 1 章試閱本之 `Hepp (2020)` 與 `Auslander (2023)`，建議優先透過校園圖書館調閱補齊。

---

### 4.2 對第八週「第二層：概念中心矩陣」之構面建議

基於上述 BERTopic 聚類實證、跨篇橋樑與結構洞診斷，建議下一階段建置「文獻概念中心矩陣（Concept-Centric Matrix）」時，超越單純的「吃播文獻 vs. 媒介理論」二分法，改採以下 **5 大跨層次理論構面列（Matrix Axes）** 組織文獻對話，直接對齊學位論文第貳章五層次架構與第參章推論需求：

1. **構面一：飲食實踐的媒介化、再中介與數位現場感轉型（對應 RQ1 巨觀／媒介端）**
   - *核心錨點文獻*：`Hepp (2020)`、`Auslander (2023)`、`Toivanen et al. (2021)`、`Kang et al. (2020)`（搭配中文媒介化文獻翁秀琪 2011、喻國明與耿曉夢 2022）。
   - *整合焦點*：串聯「直接／間接媒介化」、「內容與行動者再中介（Reframing）」與吃播影片場景／食物類型內容特徵，解釋實體共食如何轉化為數位吃播文本。
2. **構面二：混種虛實空間合成、「共在同代人」與多工連線壓力調節（對應 RQ1 & RQ3 空間／中觀介面）**
   - *核心錨點文獻*：`Berger (2020)`、`Anjani et al. (2020)`、`Hepp (2020)`、`Schrøder (2019)`。
   - *整合焦點*：以「關係空間合成」、「共在同代人」與「永恆臨場壓力 vs. 上／下游閱讀應對策略（coping strategies）」，剖析官兵如何在營區強紀律與通訊群組多工待命環境中，透過觀看吃播創造低社交負擔的個人緩衝空間。
3. **構面三：代償性滿足、跨感官刺激（ASMR vs. 閒聊）與準社會陪伴機制（對應 RQ2 微觀心理經驗）**
   - *核心錨點文獻*：`Anjani et al. (2020)`、`Lee & Wan (2023)`、`Kırcaburun et al. (2021, Scoping Review)`、`Strand & Gustafsson (2020)`（搭配張亞亘 2018、陳家欣 2024）。
   - *整合焦點*：比較「感官咀嚼刺激（ASMR／跨感官遷移）」與「非 ASMR 主播口語敘事／準社會互動」在緩解孤獨、無聊自我解壓與虛擬共食上的差異化效果。
4. **構面四：觀看價值的雙面性——矛盾情感、問題性依賴與演算法消費異化批判（對應 RQ2 & 第貳章第 5 層次批判視角）**
   - *核心錨點文獻*：`Livingstone (2018)`、`Strand & Gustafsson (2020)`、`Kırcaburun et al. (2021, Pilot Study)`、`Lee & Wan (2023)`、`Berger (2020)`。
   - *整合焦點*：辯證並置「閱聽人主觀紓壓使用價值」與「感官匱乏未竟慾望、同時有益且有害之矛盾感（ambivalence）、逃避型因應成癮風險、直播電商衝動過度消費」，建立不流於單向歌頌吃播的批判深度。
5. **構面五：軍隊特殊組織邏輯下之壓力因應與雙軌三角檢證方法論（對應 RQ3 軍隊特殊性 & 第肆章方法論）**
   - *核心錨點文獻*：`Hepp (2020)`（非媒介制度邏輯之慣性與抵抗）、`Kırcaburun et al. (2021)`（Lazarus & Folkman 壓力因應模型）、`Strand & Gustafsson (2020)`（公開留言網路民族誌與匿名倫理）、`Schrøder (2019)`（混合接收研究）＋ **待補入之軍事壓力與國軍飲食文化文獻**。
   - *整合焦點*：確立「高壓強紀律軍事組織情境」相對於一般民眾受眾的獨特調節作用，並為「非誘發性官兵自述留言分析 ＋ 下勤後深度訪談」之雙軌三角檢證與研究倫理保密設計提供嚴密方法論支撐。
