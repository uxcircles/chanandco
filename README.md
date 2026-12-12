# Chan & Co 概念網站（UX CIRCLES）

為倫敦查令十字 **Chan & Co**（特許公認會計師及法定核數師，Golden Cross House, 8 Duncannon Street）製作的非官方重新設計概念。官方網站：https://www.chanandco.com/

- 網址：https://uxcircles.github.io/chanandco/ （英文） · https://uxcircles.github.io/chanandco/zh/ （繁體中文）
- 每頁頂部有概念橫條，頁尾有 UX CIRCLES 標示；全站 `noindex, nofollow`，`robots.txt` 禁止收錄。

## 頁面

| 頁面 | 英文 | 中文 |
| --- | --- | --- |
| 主頁（街景標註、六項服務、自僱 vs 有限公司估算、地圖） | `index.html` | `zh/index.html` |
| 服務 | `services.html` | `zh/services.html` |
| 到訪及聯絡（地圖、步行時間、mailto 表格） | `contact.html` | `zh/contact.html` |
| 私隱聲明（草稿） | `privacy.html` | `zh/privacy.html` |
| 無障礙聲明 | `accessibility.html` | `zh/accessibility.html` |
| 404 | `404.html` | — |

## 如何修改

```bash
python3 _build/pages.py     # 由 L(英文, 中文) 產生全部 HTML
python3 _build/fonts.py     # 改了中文字後重新子集化字型
python3 _build/routes.py    # 重新計算車站步行路線（routing.openstreetmap.de）
```

改 CSS / JS 後，把 `_build/pages.py` 的 `V` 加一（快取）。

## 設計概念

- **招牌元素：三角石樓。** Golden Cross House 是夾在 Strand 與 Duncannon Street 之間的楔形島狀大樓，正對特拉法加廣場。楔形出現在：標誌、favicon、地圖標記、服務編號、清單符號、手機底部按鈕、主圖左下角的斜切、404 頁（「This page isn't in the triangle」）。
- **主圖類型：`street-view`。** 從 Strand 拍的 Golden Cross House 弧形轉角，上面標註「Chan & Co is in here」、Duncannon Street、Strand、Trafalgar Square。作品集內首次使用。
- **字型：** Marcellus（標題；仿刻石銘文，呼應 1930 年代的波特蘭石外牆及廣場紀念碑）＋ Source Sans 3（內文，16px 以上）＋ Noto Serif TC / Noto Sans TC（中文，子集化）。
- **顏色（取自地方）：** 波特蘭石 `#eee8dc`、特拉法加廣場獅子及噴泉的銅綠 `#1f3d36`、「Golden Cross」的金 `#d1a447`（深金 `#7d5613` 用於淺底文字）。
- **標題：** EN「The accountants in the stone triangle at Charing Cross」／中「查令十字，三角石樓裡的會計師」。
- **工具：** 自僱 vs 有限公司估算（2026/27 英格蘭稅率），對應他們的「Business start-up」服務。
- **刻意與之前會計師網站不同：** Tan & Co（split-info-card、Fraunces、紅）、IQTi（split-arch-photo、藍）、William Lai（split-info-card、Hanken/Newsreader）。本站沒有拱形圖、沒有浮動標籤群、沒有 HMRC 倒數卡、沒有斜體強調句。
- **主頁字數：** 約 420 字（上限 650）；圖片佔主頁約 38%。

## 資料來源（需由 Chan & Co 確認）

官方網站對自動擷取回應 403，以下資料來自搜尋引擎索引的官方頁面及公開名冊：

| 資料 | 來源 |
| --- | --- |
| 特許公認會計師及註冊核數師；1997 年成立；客戶行業：餐飲、專業人士、服務業、建築業、製造業、零售業 | chanandco.com/about-us（用戶截圖，2026-12-12） |
| 地址 Golden Cross House, 8 Duncannon Street, London WC2N 4JF；電話 02074382021；電郵 john@chanandco.com | chanandco.com/contact-us（搜尋摘要） |
| 六項服務及內容（創業、合規/審計、顧問及系統、投資及退休金〔不銷售產品，轉介獨立顧問〕、支援/管理賬目、稅務） | chanandco.com/services/*（搜尋摘要） |
| Mr John Chan FCCA，ACCA，法定核數師，Chan & Co 東主 | auditregister.org.uk |
| 大樓為三角形；正對特拉法加廣場 | Regus / Buildington 物業資料 |
| 步行時間 | routing.openstreetmap.de（每分鐘 80 米） |

**待確認：** 營業時間（未列出）、是否提供中文服務（中文版只是語言版本，沒有聲稱會說中文）、入口位置、收費、John Chan 的照片（本站沒有使用任何人像）。

估算工具假設：英格蘭稅率；個人免稅額 £12,570（收入超過 £100,000 遞減）；第 4 類國民保險 6%/2%；股息稅 10.75%/35.75%/39.35%（2026 年 4 月起），股息免稅額 £500；公司稅 19%–25% 及邊際寬減；僱主國民保險 15%（£5,000 以上，單一董事公司不適用 Employment Allowance）；董事薪金 £12,570，其餘全數派息。標示「只屬估算，並非建議」。

## 圖片來源

全部為 Creative Commons 相片（沒有 Chan & Co 自己的相片可用）：

| 檔案 | 內容 | 作者 / 來源 | 授權 |
| --- | --- | --- | --- |
| `golden-cross-house.webp`, `golden-cross-house-tall.webp` | 從 Strand 望 Golden Cross House 轉角 | David Howard, https://www.geograph.org.uk/photo/7503263 | CC BY-SA 2.0 |
| `golden-cross-trafalgar.webp` | 從特拉法加廣場望 Golden Cross House | Robert Lamb, https://www.geograph.org.uk/photo/3981490 | CC BY-SA 2.0 |
| `golden-cross-house-close.webp` | Golden Cross House 外牆 | N Chadwick, https://www.geograph.org.uk/photo/6466195 | CC BY-SA 2.0 |
| `duncannon-street.webp` | Duncannon Street 及 St Martin-in-the-Fields | Freepenguin, https://commons.wikimedia.org/wiki/File:Duncannon_Street,_London.jpg | CC BY-SA 3.0 |
| `duncannon-trafalgar.webp` | Duncannon Street 望向特拉法加廣場 | Robert Lamb, https://www.geograph.org.uk/photo/3981388 | CC BY-SA 2.0 |
| `phone-box-gallery.webp` | Duncannon Street 紅色電話亭 | Chris Downer, https://www.geograph.org.uk/photo/3684880 | CC BY-SA 2.0 |
| `phone-boxes-night.webp` | Duncannon Street 夜晚的電話亭 | Robin Sones, https://www.geograph.org.uk/photo/6580918 | CC BY-SA 2.0 |

地圖：MapLibre GL JS（BSD）＋ OpenFreeMap / OpenStreetMap。
