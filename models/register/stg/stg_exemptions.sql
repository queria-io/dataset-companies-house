{# 免除の記録を、1 行に 1 つの期間にする。期間の無い記録（items が空）は載せない #}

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
        unnest(json_extract(exemption, '$.items[*]')) as period
    from exemptions
)

select
    company_number,
    exemption_type,
    cast(period ->> '$.exempt_from' as date) as exempt_from,
    cast(period ->> '$.exempt_to' as date) as exempt_to,
    retrieved_at,
    'https://find-and-update.company-information.service.gov.uk/company/' || company_number
    || '/persons-with-significant-control' as source_url
from periods
