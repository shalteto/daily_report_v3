import streamlit as st
from page_parts.upload_daily_report import upsert_daily_report

from st_init import with_init


@with_init
def main():
    upsert_daily_report()


if __name__ == "__main__":
    main()
