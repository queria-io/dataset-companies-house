-- 1 行が 1 社
select company_number
from {{ ref('companies') }}
group by company_number
having count(*) > 1 or company_number is null
