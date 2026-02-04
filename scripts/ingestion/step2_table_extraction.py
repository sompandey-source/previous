import camelot
from pathlib import Path

PDF_PATH = Path("../data/sample_boq.pdf")
OUTPUT_DIR = Path("../outputs/tables")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("Trying LATTICE mode (tables with borders)...")
tables_lattice = camelot.read_pdf(
    str(PDF_PATH),
    pages="all",
    flavor="lattice"
)

print(f"Lattice tables found: {tables_lattice.n}")

print("Trying STREAM mode (tables without borders)...")
tables_stream = camelot.read_pdf(
    str(PDF_PATH),
    pages="all",
    flavor="stream"
)

print(f"Stream tables found: {tables_stream.n}")

table_count = 0

for table in tables_lattice:
    table_count += 1
    table.df.to_csv(OUTPUT_DIR / f"lattice_table_{table_count}.csv", index=False)

for table in tables_stream:
    table_count += 1
    table.df.to_csv(OUTPUT_DIR / f"stream_table_{table_count}.csv", index=False)

print(f"Saved {table_count} tables to outputs/tables/")
