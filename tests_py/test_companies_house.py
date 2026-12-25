import pytest

from pipelines.companies_house import joined_lines, latest_file


def test_latest_file_takes_the_newest():
    html = 'href="BasicCompanyDataAsOneFile-2026-11-30.zip" href="BasicCompanyDataAsOneFile-2026-12-25.zip"'
    assert latest_file(html) == ("BasicCompanyDataAsOneFile-2026-12-25.zip", "2026-12-25")


def test_latest_file_stops_when_the_page_has_no_file():
    with pytest.raises(RuntimeError):
        latest_file("Service Unavailable")


def test_joined_lines_restores_a_broken_line():
    lines = [b'"A","1"\n', b'"B"\n', b',"2"\n', b"\n", b'"C","3"\n']
    assert list(joined_lines(lines)) == [b'"A","1"\n', b'"B","2"\n', b'"C","3"\n']
