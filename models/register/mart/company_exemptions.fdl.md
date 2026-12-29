---
$schema: https://fdl.queria.io/schemas/table/v1.json
table: register.company_exemptions
title:
  ja: 株式が市場で取引される PLC の免除
  en: Exemptions of publicly traded PLCs
description:
  ja: |-
    株式が市場で取引されていることなどを理由に、支配者（PSC）の届け出を免除された PLC の記録です。1 行が 1 社の 1 種類の 1 期間です。

    - 英国の規制市場で株式が取引されている会社は、種類が `psc-exempt-as-trading-on-uk-regulated-market` で、終了日が NULL の行です
    - 上場企業の一覧ではありません。上場していても記録の無い会社や、記録が終了したままの会社があります
    - 規制市場ではない AIM の会社の多くは、有効な免除がありません
  en: |-
    Records of PLCs exempt from reporting persons with significant control (PSC), for example because their shares are traded on a market. One row is one period of one exemption type of one company.

    - Companies whose shares trade on a UK regulated market have the type `psc-exempt-as-trading-on-uk-regulated-market` and no end date
    - This is not a list of listed companies. Some listed companies have no exemption on record, or only an ended one
    - AIM is not a regulated market, so most AIM companies have no active exemption
primary_key: [company_number, exemption_type, period_order]
sources: [public-data-api]
columns:
  - name: company_number
    title:
      ja: 会社番号
      en: Company number
    description:
      ja: "8 文字。companies の company_number と結び付く"
      en: "8 characters. Matches company_number in companies"
  - name: exemption_type
    title:
      ja: 免除の種類
      en: Exemption type
    description:
      ja: "免除の理由。値の意味はテーブルのガイドにある"
      en: "Reason for the exemption. The table guide explains the values"
    dimension: categorical
  - name: period_order
    title:
      ja: 期間の順番
      en: Period order
    description:
      ja: "API が返した順。1 から始まる"
      en: "Order in the API response, starting at 1"
  - name: exempt_from
    title:
      ja: 免除の開始日
      en: Exempt from
    description:
      ja: "NULL は開始の日付が無いことを示す"
      en: "NULL means no start date is on record"
  - name: exempt_to
    title:
      ja: 免除の終了日
      en: Exempt to
    description:
      ja: "NULL は終了の記録が無いことを示す"
      en: "NULL means no end is on record"
  - name: retrieved_at
    title:
      ja: 取得日時
      en: Retrieved at
  - name: source_url
    title:
      ja: 出典の URL
      en: Source URL
    description:
      ja: "Companies House の会社のページ（支配者の欄）"
      en: "Company page of Companies House (persons with significant control)"
---
# 株式が市場で取引される PLC の免除

英国の会社は、支配者（PSC。議決権の 25% を超えて持つ人など）を登記所に届け出ます。株式が市場で取引されている会社は、この届け出を免除されます。このテーブルは、PLC の免除の記録です。1 行が 1 社の 1 種類の 1 期間です。

## 免除の種類

| exemption_type | 理由 |
| --- | --- |
| `psc-exempt-as-trading-on-uk-regulated-market` | 議決権のある株式が、英国の規制市場（ロンドン証券取引所の主市場など）で取引されている |
| `psc-exempt-as-trading-on-eu-regulated-market` | 議決権のある株式が、EU の規制市場で取引されている |
| `psc-exempt-as-trading-on-regulated-market` | 議決権のある株式が、規制市場で取引されている（英国と EU に分かれる前の種類） |
| `psc-exempt-as-shares-admitted-on-market` | 議決権のある株式が、法令で定めた英国外の市場で取引されている |
| `disclosure-transparency-rules-chapter-five-applies` | 金融当局の開示規則（DTR）の第 5 章の対象になっている |

## 使うときの注意

- 会社の届け出による記録です。上場していても、記録の無い会社や、記録が終了したままの会社があります
- 同じ種類の記録に、開始日が同じで、終了日のある行と無い行が両方ある会社が 7 社あります（2026-12-26 時点）。登記所の記録のまま載せています
- 終了日が開始日より前の行も、登記所の記録のまま載せています
- 清算中の会社にも、終了していない免除が残っています。営業中の会社に絞るときは、companies の company_status も条件に入れます
- 期間の記載が無い免除は載せていません
- 対象は PLC だけです。勅許会社（Royal Charter Company）や、外国で設立された会社は含みません
