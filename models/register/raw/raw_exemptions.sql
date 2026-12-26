{# PLC の免除の記録（API の応答の JSON）。1 行が 1 社。記録の無い会社は body が NULL #}

select * from read_parquet('data/exemptions.parquet')
