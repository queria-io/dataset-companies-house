-- 1 行が 1 社の 1 つの旧名
select company_number
from {{ ref('company_previous_names') }}
group by company_number, changed_date, previous_name
having count(*) > 1
