---
name: lp-designer
description: イベント・セミナー・勉強会向けのLP（ランディングページ）バナー画像を自動生成するSkill。ユーザーからイベント情報をヒアリングし、8種類のプロデザインテンプレートから最適なものを選択して9:16縦型バナーを生成する。プロデザイナー視点での採点（100点満点）とAIっぽさを排除した100点化改善ループも実行する。「LP画像を作りたい」「バナーを作って」「セミナー告知画像」などのリクエストで使用すること。
---

# LP Designer Skill

## 概要

このSkillは4フェーズで動作する。**第1ヒアリング → 第2ヒアリング → デザイン生成（nano banana） → 採点・100点化**の順に必ず実行すること。

生成前に必ずLP設計原則ファイルを読み込み、訴求構造とレイアウト崩れ防止の知識を適用すること。

```
READ: /home/ubuntu/skills/lp-designer/references/lp_design_principles.md
```

---

## Phase 1: 第1ヒアリング（イベント情報）

ユーザーがLP/バナー画像の作成を依頼したら、**以下の5項目を一度にまとめて質問する**。

> LP画像を作成します。まず以下の5点を教えてください。
>
> ① イベント名（例：AI活用マーケティング勉強会）
> ② サブタイトル・キャッチコピー（例：SNS毎日投稿はもう不要）
> ③ 参加者特典の有無（例：豪華10大特典あり / なし）
> ④ 講師の肩書きと名前（例：AIクリエイター 講師 瀬戸 潤）
> ⑤ 日付・時間（例：10.15 MONDAY 10:00-12:00）

---

## Phase 2: 第2ヒアリング（デザイン・人物）

第1ヒアリングの回答を受け取ったら、続けて**以下の2点を質問する**。

### 質問A: テンプレート選択

以下の8種類のテンプレートの特徴を提示し、何番が希望かを聞く。

> 次に、デザインのスタイルを選んでください。
>
> | No. | テンプレート名 | 雰囲気・特徴 | 向いているイベント |
> |---|---|---|---|
> | 1 | サイバーダーク | 漆黒×シアン×ゴールド。テクノロジー感と権威性が共存するクールな高級感 | AI・IT・ビジネス系（男性・中性向け） |
> | 2 | ライトブルーパステル | 白×ライトブルー×ペールピンク。清潔感と先進性を持つ明るいエレガンス | 女性向けビジネス・ライフスタイル |
> | 3 | ラグジュアリーゴールド | 白×ベージュ×ゴールド。箔押しのような光沢と透明感が漂うプレミアム感 | 美容・健康・高単価（女性向け） |
> | 4 | ローズレッド | 深紅×ローズピンク×ゴールド。情熱的で華やかな女性の自立をイメージ | 在宅ワーク・副業・デザイン系（女性向け） |
> | 5 | ベージュブラウン | ホワイトグレー×ベージュブラウン×ゴールド。落ち着いた信頼感と権威性 | コンサル・士業・高単価（男女） |
> | 6 | コズミックネイビー | 深宇宙ネイビー×シルバー×エメラルド。未来志向のサイバーな空気感 | AI・テクノロジー・未来志向（男性・中性） |
> | 7 | フォレストグリーン | ライトグリーン×ホワイト×ゴールド。爽やかで信頼感のあるハイキートーン | 環境・健康・ウェルネス（男女） |
> | 8 | ミッドナイトパープル | 深紫×漆黒×シャンパンゴールド。神秘的で高貴なプレミアム感 | スピリチュアル・コーチング・自己啓発 |
>
> 何番のデザインにしますか？（複数候補でも可）

### 質問B: 人物画像

> 講師や登壇者の写真はありますか？
>
> - **ある場合**: 画像を添付してください。
> - **ない場合**: お任せで生成します。以下を教えてください。
>   - 性別（男性 / 女性）
>   - 年齢層（例：30代 / 40代）
>   - 雰囲気の希望があれば（例：クール・明るい・知的など）

---

## Phase 3: デザイン生成（nano banana 一括生成）

### Step 1: 設計原則の適用

選択されたテンプレートのreferenceファイルを読み込む。

```
READ: /home/ubuntu/skills/lp-designer/references/template_0X_XXXXX.md
```

**プロンプト構築前に、lp_design_principles.md の以下を必ず適用する。**

1. ヒアリング情報を「5層の訴求構造」に整理する（フック→メインプロミス→サポート→信頼→行動喚起）
2. 画像を「5ゾーン分割」でレイアウト設計する（各要素のy座標をpxで決定する）
3. 文字サイズ比率を数値で確定する（メインタイトル90〜120px基準）
4. 人物の配置・構図・ライティングを具体的に決定する

### Step 2: nano banana 用プロンプトの構築ルール

スライドコンテンツファイル `/tmp/lp_slide_content.md` を作成し、以下の構造でプロンプトを記述する。**テンプレートのプロンプトをベースに、ヒアリング情報を差し込む。**

```markdown
# [イベント名]

## Slide 1

[完成プロンプトをここに記述]
```

**プロンプトに必ず含める固定セクション（全テンプレート共通）:**

```
=== VISUAL HIERARCHY (STRICTLY FOLLOW) ===
1st priority: MAIN TITLE — largest element, maximum visual weight, center of attention
2nd priority: HOOK COPY (badges/bands) — second largest, high-contrast accent color
3rd priority: INSTRUCTOR NAME — authoritative elegant font, clearly readable
4th priority: DATE/TIME — large clear numbers, action-triggering
5th priority: DECORATIVE ELEMENTS — supporting role only, NEVER dominant over text

=== 5-ZONE LAYOUT (STRICTLY FOLLOW) ===
ZONE 1 (top 15%,    y=0–288px):    Hook copy badges/bands — [サブコピー1] [サブコピー2]
ZONE 2 (15–50%,    y=288–960px):   MAIN TITLE — [イベント名] — LARGEST TEXT
ZONE 3 (50–65%,    y=960–1248px):  Support copy + Instructor — [その他コピー] [講師情報]
ZONE 4 (65–75%,    y=1248–1440px): Date/Time — [日時情報]
ZONE 5 (bottom 25%, y=1440–1920px): Bottom panel + Medal — [特典情報]

=== PERSON PLACEMENT ===
Person occupies RIGHT side only (x=540px to 1080px). NEVER place person in left text area.
Person's gaze direction must face toward the main title (left-facing).
[人物の具体的な指示をここに記述]

=== STRICT RULES — DO NOT VIOLATE ===
- DO NOT overlap main title text with person's face or body
- DO NOT make any text smaller than 22px
- DO NOT use more than 3 font sizes per zone
- DO NOT place person in the left half (text area)
- DO NOT let decorative elements obscure text readability
- ENSURE all Japanese text rendered EXACTLY as written — no missing characters, no typos
- ENSURE text-to-background contrast ratio minimum 4.5:1
- ENSURE main title is visually the LARGEST and MOST PROMINENT element
- ENSURE the overall impression is: professional, premium, commercial quality LP banner
```

### Step 3: slides ツールで生成

- `slide_count`: 1
- `generate_mode`: `image`
- `slide_content_file_path`: `/tmp/lp_slide_content.md`

---

## Phase 4: 採点・100点化

### 採点表（100点満点）

生成後、必ず以下の5項目で採点してユーザーに提示する。

| 採点項目 | 満点 | 評価観点 |
|---|---|---|
| 訴求構造の明確さ | 20点 | 5層の訴求階層が視覚的に伝わるか。メインコピーが最も目立つか |
| タイポグラフィ精度 | 20点 | 文字グラデーション・グロー・サイズ階層・斜体の疾走感 |
| レイアウト整合性 | 20点 | ゾーン分割の遵守・余白・人物とテキストの干渉なし |
| 装飾・質感の完成度 | 20点 | グロー・メダル・パネル枠・人物の精度 |
| 高級感・AIっぽさのなさ | 20点 | 人物リアリティ・全体の洗練度・商用クオリティ |

採点後、各項目の**具体的な改善点**を伝える。

### 100点化ループ

採点が90点未満の場合、lp_design_principles.md の「失敗パターンと対処法」を参照し、該当する改善指示をプロンプトに追加して nano banana で再生成する。改善後は必ず再採点し、**90点以上になるまでループを継続する。**

---

## テンプレート一覧

| No. | ファイル名 |
|---|---|
| 01 | template_01_cyber_dark.md |
| 02 | template_02_light_pastel.md |
| 03 | template_03_luxury_gold.md |
| 04 | template_04_rose_red.md |
| 05 | template_05_beige_brown.md |
| 06 | template_06_cosmic_navy.md |
| 07 | template_07_forest_green.md |
| 08 | template_08_midnight_purple.md |
