"""Companies House の会社の全件ファイルと、PLC の免除の記録（API）を取得し、取得したままの形で Parquet に書く。"""

import base64
import json
import logging
import os
import re
import time
import zipfile
from collections.abc import Iterable, Iterator
from datetime import datetime, timezone
from pathlib import Path

import duckdb

from shared.fetch import fetch, fetch_file, write_atomic

logger = logging.getLogger(__name__)

USER_AGENT = "queria-dataset-companies-house"
SITE = "https://download.companieshouse.gov.uk"
PAGE = f"{SITE}/en_output.html"
API = "https://api.company-information.service.gov.uk"
# API の上限は 5 分に 600 回
REQUEST_INTERVAL = 0.55
FILE = re.compile(r"BasicCompanyDataAsOneFile-(\d{4}-\d{2}-\d{2})\.zip")


def latest_file(html: str) -> tuple[str, str]:
    """ページに載っている全件ファイルのうち、新しいものの名前と基準日。"""
    found = max(FILE.finditer(html), key=lambda match: match[1], default=None)
    if found is None:
        raise RuntimeError(f"no company data file on {PAGE}")
    return found[0], found[1]


def joined_lines(lines: Iterable[bytes]) -> Iterator[bytes]:
    """途中で改行された行を 1 行に戻す。続きの行はカンマで始まる。空行は捨てる。"""
    current = b""
    for line in lines:
        if line.startswith(b","):
            current = current.rstrip(b"\r\n") + line
        elif line.strip():
            if current:
                yield current
            current = line
    if current:
        yield current


def to_parquet(source: str, path: Path) -> int:
    with duckdb.connect() as conn:
        conn.execute(f"COPY (FROM {source}) TO '{path}' (COMPRESSION zstd)")
        return conn.execute(f"SELECT count(*) FROM '{path}'").fetchone()[0]


def fetch_companies(data: Path) -> dict:
    name, published_on = latest_file(fetch(PAGE, user_agent=USER_AGENT).decode())
    archive, csv = data / name, data / "companies.csv"
    record = fetch_file(f"{SITE}/{name}", archive, user_agent=USER_AGENT, timeout=600)
    with zipfile.ZipFile(archive) as zipped:
        (member,) = zipped.namelist()
        with zipped.open(member) as source, csv.open("wb") as target:
            target.writelines(joined_lines(source))
    archive.unlink()
    rows = to_parquet(
        f"read_csv('{csv}', all_varchar = true, header = true, delim = ',', quote = '\"', escape = '\"')",
        data / "companies.parquet",
    )
    csv.unlink()
    logger.info("companies: %d rows", rows)
    return {**record, "page_url": PAGE, "published_on": published_on}


def public_limited_companies(data: Path) -> list[str]:
    limit = os.environ.get("COMPANIES_HOUSE_PLC_LIMIT") or "NULL"
    with duckdb.connect() as conn:
        rows = conn.execute(
            f"""SELECT "CompanyNumber" FROM '{data / "companies.parquet"}'
            WHERE "CompanyCategory" = 'Public Limited Company' ORDER BY 1 LIMIT {limit}"""
        ).fetchall()
    return [number for (number,) in rows]


def fetch_exemptions(number: str, key: str) -> dict:
    """1 社の免除の記録。記録の無い会社は 404 が返るので、body を None にする。"""
    body = fetch(
        f"{API}/company/{number}/exemptions",
        headers={"Authorization": "Basic " + base64.b64encode(f"{key}:".encode()).decode()},
        user_agent=USER_AGENT,
        not_found_ok=True,
        # 上限を超えて 429 が返ったときに、次の 5 分まで待てる回数
        retries=6,
    )
    return {
        "company_number": number,
        "body": body and body.decode(),
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
    }


def fetch_all_exemptions(data: Path) -> None:
    key = os.environ["COMPANIES_HOUSE_API_KEY"].strip()
    lines = data / "exemptions.jsonl"
    with lines.open("w") as target:
        for number in public_limited_companies(data):
            started = time.monotonic()
            target.write(json.dumps(fetch_exemptions(number, key)) + "\n")
            time.sleep(max(0, REQUEST_INTERVAL - (time.monotonic() - started)))
    columns = "{company_number: 'VARCHAR', body: 'VARCHAR', retrieved_at: 'TIMESTAMPTZ'}"
    rows = to_parquet(
        f"read_json('{lines}', format = 'newline_delimited', columns = {columns})", data / "exemptions.parquet"
    )
    lines.unlink()
    logger.info("exemptions: %d companies", rows)


def fetch_all(data: Path) -> None:
    data.mkdir(exist_ok=True)
    source = data / "source_file.json"
    write_atomic(source, json.dumps([fetch_companies(data)]).encode())
    to_parquet(f"read_json('{source}', format = 'array')", data / "source_file.parquet")
    fetch_all_exemptions(data)
