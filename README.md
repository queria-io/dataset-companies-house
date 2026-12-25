# 英国の会社登記（Companies House）

英国の登記所（Companies House）に登記されている会社の全件を収録した Queria のデータセット（`queria/companies_house`）です。登記所が公開している全件ファイル（Free Company Data Product）から、毎週作り直します。

| テーブル | 内容 |
| --- | --- |
| `register.companies` | 会社。会社番号・名前・種類・状態・設立日・住所・決算書の種類と期限 |
| `register.company_industries` | 会社の業種（英国標準産業分類 SIC） |
| `register.company_previous_names` | 会社の旧名 |
| `register.source_files` | 取得したファイル |

```sql
-- 連結の決算書を出している PLC（株式を公開できる会社）と主な業種
SELECT c.company_number, c.name, i.industry_name, c.last_accounts_date
FROM companies_house.register.companies AS c
LEFT JOIN companies_house.register.company_industries AS i
  ON i.company_number = c.company_number AND i.industry_order = 1
WHERE c.company_type = 'Public Limited Company'
  AND c.accounts_type = 'GROUP'
```

## 注意

- 会社番号は 8 文字の文字列です。先頭の 0 を落とすと、ほかのデータと結合できません
- 会社が上場しているかどうかは、元のファイルに無いので分かりません。PLC の多くは上場していません
- 住所の国や町は届け出のままの表記です。同じ国でも `ENGLAND` と `UNITED KINGDOM` があります

## 載せていないもの

- 解散して登記が閉じた会社。元のファイルが登記中の会社だけのためです
- 住所の気付（care of）。個人の名前が多く含まれるためです
- 決算書の中身・役員・株主

## 出典と利用条件

[Companies House](https://www.gov.uk/government/organisations/companies-house) の [Free Company Data Product](https://download.companieshouse.gov.uk/en_output.html) を加工して作成しています。Companies House は、登記の情報の使い方に決まりや条件を付けていません（[Using Companies House data](https://www.gov.uk/guidance/companies-house-data-products#using-companies-house-data)）。使う人が、個人情報保護などの法令を守る必要があります。Companies House が内容を保証・承認するものではありません。
