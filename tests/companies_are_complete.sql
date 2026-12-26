-- 登記中の会社は 500 万社を超える。途中で切れたファイルを公開しない。番号・名前・種類の無い行もない
select count(*) as companies
from {{ ref('companies') }}
having count(*) < 5000000 or count(name) < count(*) or count(company_type) < count(*)
