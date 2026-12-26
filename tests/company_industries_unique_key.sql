-- 1 行が 1 社の 1 業種
select company_number, industry_order
from {{ ref('company_industries') }}
group by all
having count(*) > 1
