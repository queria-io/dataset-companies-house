{# 会社の旧名。10 組の列を、1 行に 1 つにする #}

{% for i in range(1, 11) %}
select
    "CompanyNumber" as company_number,
    trim("PreviousName_{{ i }}.CompanyName") as previous_name,
    {{ uk_date('"PreviousName_' ~ i ~ '.CONDATE"') }} as changed_date
from {{ ref('raw_companies') }}
where "PreviousName_{{ i }}.CompanyName" is not null
{% if not loop.last %}union all{% endif %}
{% endfor %}
