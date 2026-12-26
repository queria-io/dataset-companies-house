# ビルドと更新

```bash
git clone https://github.com/queria-io/dataset-shared.git shared  # 更新は git -C shared pull
uv sync
scripts/build.sh   # fdl clone → python main.py → fdl commit
```

公開せずに確かめるときは、手元の DuckDB ファイルに作ります。

```bash
uv run python -c "import main; main.fetch()"
uv run dbt build --profiles-dir ci
PYTHONPATH=. uv run --with pytest pytest tests_py
```

- `pipelines/companies_house.py` が全件の CSV（zip で約 470MB、展開すると約 2.7GB）を取得し、`data/` に Parquet で書きます
- 元の CSV には、1 社の行が途中で改行されていることがあります。続きの行をつないでから読みます
- 毎回、全件を取得して表を作り直します。取得と変換は約 1 分、dbt は約 15 秒です
