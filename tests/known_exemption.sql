-- よく知られた上場企業に、英国の規制市場で取引されていることによる免除がある
select 1
where not exists (
    select 1 from {{ ref('company_exemptions') }}
    where company_number = '00102498'
        and exemption_type = 'psc-exempt-as-trading-on-uk-regulated-market'
        and exempt_from = date '2018-05-05'
        and exempt_to is null
)
