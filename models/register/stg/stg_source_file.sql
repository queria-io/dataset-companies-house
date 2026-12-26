{# 取得したファイルの記録 #}

select * from {{ ref('raw_source_file') }}
