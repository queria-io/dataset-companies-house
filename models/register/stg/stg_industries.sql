{# 会社の業種。1 つの会社の 4 列までの「コード - 名前」を、1 行に 1 つにする #}

{% for i in range(1, 5) %}
select
    "CompanyNumber" as company_number,
    {{ i }} as industry_order,
    split_part("SICCode.SicText_{{ i }}", ' - ', 1) as industry_code,
    substr("SICCode.SicText_{{ i }}", strpos("SICCode.SicText_{{ i }}", ' - ') + 3) as industry_name
from {{ ref('raw_companies') }}
where "SICCode.SicText_{{ i }}" like '% - %'
{% if not loop.last %}union all{% endif %}
{% endfor %}
