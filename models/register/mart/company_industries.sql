{# 会社の業種（SIC コード）。1 行が 1 社の 1 業種 #}

select
    *,
    (select sha256 from {{ ref('stg_source_file') }}) as source_sha256
from {{ ref('stg_industries') }}
order by company_number, industry_order
