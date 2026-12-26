"""Companies House の Free Company Data Product から、登記中の会社の全件を取得し、取得したままの列で Parquet に書く。"""

import json
import logging
import re
import zipfile
from collections.abc import Iterable, Iterator
from pathlib import Path

import duckdb

from shared.fetch import fetch, fetch_file, write_atomic

logger = logging.getLogger(__name__)

USER_AGENT = "queria-dataset-companies-house"
SITE = "https://download.companieshouse.gov.uk"
PAGE = f"{SITE}/en_output.html"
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


def fetch_all(data: Path) -> None:
    data.mkdir(exist_ok=True)
    source = data / "source_file.json"
    write_atomic(source, json.dumps([fetch_companies(data)]).encode())
    to_parquet(f"read_json('{source}', format = 'array')", data / "source_file.parquet")
