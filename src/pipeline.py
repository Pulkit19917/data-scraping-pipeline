import pandas as pd
import os
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter


def clean_data(df):
    if df.empty:
        print("⚠️ No data fetched")
        return df

    df.columns = df.columns.str.lower().str.strip()

    if "name" not in df.columns:
        df["name"] = "Unknown"

    df = df.dropna(subset=["name"])

    if "rating" in df.columns:
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

    if "reviews" in df.columns:
        df["reviews"] = pd.to_numeric(df["reviews"], errors="coerce")

    df["scraped_at"] = pd.Timestamp.now()

    return df


def save_data(df):
    if df.empty:
        print("⚠️ Nothing to save")
        return

    # 🔥 THIS FIXES YOUR ISSUE
    os.makedirs("data", exist_ok=True)

    file_path = "data/output.xlsx"

    df.columns = [col.upper() for col in df.columns]

    with pd.ExcelWriter(file_path, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Data")
        ws = writer.sheets["Data"]

        # Header style
        header_fill = PatternFill(start_color="000000", end_color="000000", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF")

        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font

        # Auto width
        for col in ws.columns:
            max_len = 0
            col_letter = get_column_letter(col[0].column)

            for cell in col:
                if cell.value:
                    max_len = max(max_len, len(str(cell.value)))

            ws.column_dimensions[col_letter].width = max_len + 2

        ws.freeze_panes = "A2"

    print(f"✅ Saved → {file_path}")