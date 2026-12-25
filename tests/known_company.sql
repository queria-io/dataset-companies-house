-- よく知られた会社の番号・種類・設立日が合う
select 1
where not exists (
    select 1 from {{ ref('companies') }}
    where company_number = '00102498' and company_type = 'Public Limited Company' and incorporation_date = date '1909-04-14'
)
