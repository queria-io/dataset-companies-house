{# DD/MM/YYYY の文字列を日付にする #}
{% macro uk_date(column) %}cast(strptime({{ column }}, '%d/%m/%Y') as date){% endmacro %}
