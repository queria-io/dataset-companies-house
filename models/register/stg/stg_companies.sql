{# 会社の登記内容の型付け。気付（個人名が多い）は載せない。決算日の 9998 年は、日付が無いことを表す #}

select
    "CompanyNumber" as company_number,
    trim("CompanyName") as name,
    "CompanyCategory" as company_type,
    "CompanyStatus" as company_status,
    "CountryOfOrigin" as country_of_origin,
    {{ uk_date('"IncorporationDate"') }} as incorporation_date,
    "RegAddress.POBox" as address_po_box,
    nullif(concat_ws(', ', "RegAddress.AddressLine1", "RegAddress.AddressLine2"), '') as address,
    "RegAddress.PostTown" as address_city,
    "RegAddress.County" as address_county,
    "RegAddress.Country" as address_country,
    "RegAddress.PostCode" as address_postal_code,
    "Accounts.AccountCategory" as accounts_type,
    cast("Accounts.AccountRefMonth" as integer) as fiscal_year_end_month,
    cast("Accounts.AccountRefDay" as integer) as fiscal_year_end_day,
    case when "Accounts.LastMadeUpDate" not like '%/9998' then {{ uk_date('"Accounts.LastMadeUpDate"') }} end as last_accounts_date,
    {{ uk_date('"Accounts.NextDueDate"') }} as next_accounts_due_date,
    {{ uk_date('"ConfStmtLastMadeUpDate"') }} as last_confirmation_statement_date,
    {{ uk_date('"ConfStmtNextDueDate"') }} as next_confirmation_statement_due_date,
    cast("Mortgages.NumMortCharges" as integer) as charge_count,
    cast("Mortgages.NumMortOutstanding" as integer) as outstanding_charge_count,
    cast("Mortgages.NumMortPartSatisfied" as integer) as part_satisfied_charge_count,
    cast("Mortgages.NumMortSatisfied" as integer) as satisfied_charge_count,
    'https://find-and-update.company-information.service.gov.uk/company/' || "CompanyNumber" as source_url
from {{ ref('raw_companies') }}
