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
- 清算中の会社にも、終了していない免除が残っています。営業中の会社に絞るときは、companies の company_status も条件に入れます
- 期間の記載が無い免除は載せていません
- 対象は PLC だけです。勅許会社（Royal Charter Company）や、外国で設立された会社は含みません
