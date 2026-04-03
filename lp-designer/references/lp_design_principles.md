# LP TOP画 設計原則・訴求構造・nano banana 崩れ防止ガイド

## 1. LP TOP画の役割を理解する

LP TOP画（ファーストビュー）は、ユーザーが最初の3秒で「続きを読むか」を決める最重要エリアである。以下の3つの役割を同時に果たさなければならない。

| 役割 | 目的 | 失敗例 |
|---|---|---|
| **誰向けか**を瞬時に伝える | ターゲットが「自分ごと」と感じる | 誰にでも当てはまる抽象的なコピー |
| **何が得られるか**を約束する | ベネフィットを視覚的に強調する | 機能説明に終始してベネフィットがない |
| **信頼性**を確立する | 講師・実績・特典で権威を示す | 情報が少なく「怪しい」印象になる |

---

## 2. メインコピーの訴求構造（PASONA変形）

LP TOP画のコピーは必ず以下の階層で構成する。nano bananaへの指示時も、この階層順に要素を配置すること。

```
【第1層】フック（最上部・最大サイズ）
  → 読者の「痛み」または「欲求」を刺激するサブコピー
  → 例：「SNS毎日投稿はもう不要」「わずか500フォロワーでも1000人集客」

【第2層】メインプロミス（中央・最も大きい文字）
  → イベント名 ＝ 「何が手に入るか」の約束
  → 例：「AI共創マーケティング特別勉強会」

【第3層】サポートコピー（メインの直下）
  → 第2層の具体的な中身・方法論を補足
  → 例：「経済力と家族時間を両立させたAIエージェント活用術を大公開」

【第4層】信頼要素（中下段）
  → 講師の肩書き・名前（権威性）
  → 特典の存在（希少性・お得感）

【第5層】行動喚起（最下部）
  → 日時・参加条件（締め切り感・具体性）
```

---

## 3. 視線誘導の法則（Zの法則 / Fの法則）

nano bananaへの指示では、視線が自然に流れるよう要素を配置する。

**縦型LP（9:16）の場合はFの法則を適用する。**

```
┌─────────────────────────┐
│ ← 第1層フック（横帯）    │  ← 視線スタート（左上）
│                          │
│ ← 第2層メインタイトル    │  ← 最大面積・最強視認性
│   （左揃え or 中央）      │
│                          │
│ ← 第3層サポートコピー    │  ← タイトルの補足
│                          │
│ 講師情報 ← 第4層         │  ← 権威性の確立
│                          │
│ ← 第5層 日時・特典パネル │  ← 行動喚起（最下部）
└─────────────────────────┘
```

**人物は右側に配置し、テキストの視線誘導を妨げない。**
人物の視線は必ずメインタイトルに向けること（人物が左を向いていればテキストは右、人物が右を向いていればテキストは左）。

---

## 4. nano banana への精密指示の原則

### 原則A: ゾーン分割で指示する

画像全体を縦に5ゾーンに分割し、各ゾーンに何を配置するかを明示する。

```
ZONE 1 (top 15%,    y=0〜288px):   フックコピー帯・バッジ
ZONE 2 (15〜50%,   y=288〜960px):  メインタイトル（最大面積）
ZONE 3 (50〜65%,   y=960〜1248px): サポートコピー・講師情報
ZONE 4 (65〜75%,   y=1248〜1440px):日時・特典情報
ZONE 5 (bottom 25%, y=1440〜1920px):ボトムパネル・メダル
```

### 原則B: 文字サイズ比率を数値で指定する

| 要素 | 推奨サイズ | 役割 |
|---|---|---|
| メインタイトル | 90〜120px | 最大・最強 |
| サブコピー（フック） | 36〜48px | 第2の強さ |
| サポートコピー | 28〜36px | 補足 |
| 講師名 | 40〜52px | 権威性 |
| 講師肩書き | 22〜28px | 補足 |
| 日時数字 | 80〜100px | 視認性 |
| 日時テキスト | 24〜32px | 補足 |

### 原則C: 崩れを防ぐ禁止事項を明示する

nano bananaへの指示に必ず以下の禁止事項を含める。

```
STRICT RULES - DO NOT VIOLATE:
- DO NOT place any text outside the designated zones
- DO NOT overlap main title text with the person's face
- DO NOT make text smaller than 22px (illegible)
- DO NOT use more than 3 font sizes in the same zone
- DO NOT center-align text that should be left-aligned
- DO NOT add decorative elements that obscure text readability
- DO NOT place the person in the left half (text area)
- ENSURE all Japanese text is rendered completely without missing characters
- ENSURE color contrast ratio between text and background is at least 4.5:1
```

### 原則D: 訴求の優先順位を明示する

```
VISUAL HIERARCHY (strictly follow):
1st priority: MAIN TITLE — largest, most prominent, center of attention
2nd priority: HOOK COPY (sub badges/bands) — second largest, eye-catching color
3rd priority: INSTRUCTOR NAME — authoritative, elegant font
4th priority: DATE/TIME — clear, readable, action-triggering
5th priority: DECORATIVE ELEMENTS — supporting role only, never dominant
```

---

## 5. 人物指示の精度を上げるポイント

人物写真がない場合、以下の要素を必ず指定する。

| 指定項目 | 理由 | 例 |
|---|---|---|
| 国籍・年齢 | AIのデフォルト生成を防ぐ | Japanese, 40s |
| 服装の色 | 背景色との干渉を防ぐ | dark navy suit（背景が暗い場合） |
| 表情・姿勢 | ブランドトーンを合わせる | confident, authoritative |
| ライティング | 背景との馴染みを指定 | cyan rim light from left |
| 構図 | 画面内の占有率を固定 | waist-up, right side, 45% of image width |
| 禁止事項 | AI特有の不自然さを排除 | NOT AI-looking, realistic skin texture, natural hand |

---

## 6. 失敗パターンと対処法

| 失敗パターン | 原因 | 対処法 |
|---|---|---|
| テキストが人物に重なる | 人物配置の指定が曖昧 | 「person occupies RIGHT 45% only」と明示 |
| 文字が読めない | 背景とのコントラスト不足 | 「text contrast ratio minimum 4.5:1」を追加 |
| レイアウトが崩れる | ゾーン指定がない | 5ゾーン分割で各要素の位置をpx指定 |
| 日本語が文字化け・欠落 | 文字数が多い | 「Ensure ALL Japanese text rendered exactly, no missing characters」を強調 |
| AIっぽい人物 | リアリティ指定が弱い | 「photorealistic, 8K, studio photography, NOT AI-generated」を強調 |
| メインタイトルが小さい | 優先順位の指定がない | 「MAIN TITLE is the #1 visual priority, largest element」を明示 |
| 装飾が過剰でうるさい | 装飾の役割指定がない | 「decorative elements are SUPPORTING ROLE ONLY」を追加 |
