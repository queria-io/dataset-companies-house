-- 日付が無いことを表す 9998 年が残っていない。元のファイルの書き間違いは残すので、9000 年より後だけを見る
select company_number, last_accounts_date
from {{ ref('companies') }}
where last_accounts_date >= date '9000-01-01'
