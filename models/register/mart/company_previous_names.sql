{# 会社の旧名。1 行が 1 社の 1 つの旧名 #}

select
    distinct *,
    (select sha256 from {{ ref('stg_source_file') }}) as source_sha256
from {{ ref('stg_previous_names') }}
order by company_number, changed_date, previous_name
