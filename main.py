import os

TEXT = "Receipt Wren, which sells: Messy receipts turned into a clean expense spreadsheet in 10 minutes.\nThe job: Turn these 3 receipt lines into CSV with columns date,vendor,item,tax,total: '3 Dec 2026 Blue Mart printer paper tax 0.40 total 5.40'; '4 Dec 2026 Kopi Senja beans tax 0.90 total 12.90'; '5 Dec 2026 City Taxi…\nThe work: date,vendor,item,tax,total / 3 Dec 2026,Blue Mart,printer paper,0.40,5.40 / 4 Dec 2026,Kopi Senja,beans,0.90,12.90 / 5…\nThe Shift Lead, 74 out of 100: Columns and values all match. Write the dates as 2026-12-03 so the spreadsheet reads them as dates, and say so in one line.\nThe work again: date,vendor,item,tax,total / 2026/12/03,Blue Mart,printer paper,0.40,5.40 / 2026/12/04,Kopi Senja,beans,0.90,12.90 / 2026/12/05,City Taxi,ride,0.00,8.25 / Note: Dates use year/month/day so a spreadsheet reads them as dates.\nThe Shift Lead, 85 out of 100, hired: Header, three rows, totals intact. Slashes are not the dashed form I asked for, but they read as dates, so you start."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
