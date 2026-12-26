# ビルドと更新

```bash
git clone https://github.com/queria-io/dataset-shared.git shared  # 更新は git -C shared pull
uv sync
scripts/build.sh   # fdl clone → python main.py → fdl commit
```

`COMPANIES_HOUSE_API_KEY` に [Companies House の API キー](https://developer.company-information.service.gov.uk/)（無料、種類は REST）を入れておきます。

公開せずに確かめるときは、手元の DuckDB ファイルに作ります。

```bash
export COMPANIES_HOUSE_PLC_LIMIT=200  # 免除の記録を照会する PLC の数。省くと全社
uv run python -c "import main; main.fetch()"
uv run dbt build --profiles-dir ci
PYTHONPATH=. uv run --with pytest pytest tests_py
```

- `pipelines/companies_house.py` が全件の CSV（zip で約 470MB、展開すると約 2.7GB）を取得し、`data/` に Parquet で書きます
- 元の CSV には、1 社の行が途中で改行されていることがあります。続きの行をつないでから読みます
- 免除の記録は、PLC を 1 社ずつ API に照会します。上限が 5 分に 600 回なので、全社（約 4,400 社）で約 50 分かかります
- 毎回、全件を取得して表を作り直します。会社の全件の取得と変換は約 1 分、dbt は約 15 秒です
