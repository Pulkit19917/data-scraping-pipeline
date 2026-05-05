from src.scraper import fetch_india_business
from src.pipeline import clean_data, save_data
import webbrowser

if __name__ == "__main__":
    df = fetch_india_business("Delhi", total_results=100)

    print("Total rows:", len(df))

    df = clean_data(df)
    save_data(df)

    print("Columns:", df.columns)

    if "LINK" in df.columns:
        print(df["LINK"].head(5))

        for link in df["LINK"].dropna().head(1):
            print("Opening:", link)
            webbrowser.open(link)
    else:
        print("⚠️ LINK column missing")