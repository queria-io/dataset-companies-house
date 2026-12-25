{# 登記中の会社。1 行が 1 社 #}

select
    *,
    (select sha256 from {{ ref('stg_source_file') }}) as source_sha256
from {{ ref('stg_companies') }}
order by company_number
