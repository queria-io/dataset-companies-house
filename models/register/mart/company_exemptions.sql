{# PLC の、支配者の届け出などの免除。1 行が 1 社の 1 種類の 1 期間 #}

select *
from {{ ref('stg_exemptions') }}
order by company_number, exemption_type, period_order
