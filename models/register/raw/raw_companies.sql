{# 登記中の会社の全件（Free Company Data Product の CSV）。取得したままの形 #}

select * from read_parquet('data/companies.parquet')
