-- 1 行が 1 社の 1 種類の 1 期間
select company_number, exemption_type, period_order
from {{ ref('company_exemptions') }}
group by all
having count(*) > 1
