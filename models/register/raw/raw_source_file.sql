{# 取得したファイルの記録。pipelines/companies_house.py が書く #}

select * from read_parquet('data/source_file.parquet')
