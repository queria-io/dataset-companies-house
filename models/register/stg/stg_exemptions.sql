{# 免除の記録を、1 行に 1 つの期間にする。期間の無い記録（items が空）は載せない。
   開始日の 9999-12-31 は、日付が無いことを表す #}

with exemptions as (
    select
        company_number,
        retrieved_at,
        unnest(json_extract(body, '$.exemptions.*')) as exemption
    from {{ ref('raw_exemptions') }}
),

periods as (
    select
        company_number,
        retrieved_at,
        exemption ->> '$.exemption_type' as exemption_type,
        unnest(json_extract(exemption, '$.items[*]')) as period,
        generate_subscripts(json_extract(exemption, '$.items[*]'), 1) as period_order
    from exemptions
)

select
    company_number,
    exemption_type,
    period_order,
    nullif(cast(period ->> '$.exempt_from' as date), date '9999-12-31') as exempt_from,
    cast(period ->> '$.exempt_to' as date) as exempt_to,
    retrieved_at,
    'https://find-and-update.company-information.service.gov.uk/company/' || company_number
    || '/persons-with-significant-control' as source_url
from periods
