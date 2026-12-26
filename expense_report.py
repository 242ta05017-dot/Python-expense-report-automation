
import sys
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def load_and_clean_data(filename):
    """Read CSV data and remove rows with invalid amounts or dates."""

    required_columns = ["date", "category", "amount", "note"]

    df = pd.read_csv(filename)

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {', '.join(missing_columns)}"
        )

    original_count = len(df)

    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    df["category"] = df["category"].fillna("").astype(str).str.strip()
    df["note"] = df["note"].fillna("").astype(str).str.strip()

    valid = (
        df["amount"].notna()
        & (df["amount"] >= 0)
        & df["date"].notna()
        & (df["category"] != "")
    )

    df = df.loc[valid].copy()

    skipped = original_count - len(df)

    df["month"] = df["date"].dt.to_period("M")

    return df, skipped


def calculate_statistics(df):
    """Calculate monthly totals, category totals and largest expenses."""

    monthly_totals = (
        df.groupby("month")["amount"]
        .sum()
        .sort_index()
    )

    category_totals = (
        df.groupby("category")["amount"]
        .sum()
        .sort_values(ascending=False)
    )

    largest_expenses = {}

    for month, group in df.groupby("month"):
        largest_expenses[str(month)] = (
            group.nlargest(3, "amount")
        )

    return monthly_totals, category_totals, largest_expenses


def create_charts(monthly_totals, category_totals):
    """Create and save category bar chart and monthly line chart."""

    plt.figure(figsize=(9, 5))
    category_totals.plot(kind="bar", color="skyblue")

    plt.title("Total Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (currency units)")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig("category_totals.png")
    plt.close()

    plt.figure(figsize=(9, 5))
    monthly_totals.plot(
        kind="line",
        marker="o",
        color="green"
    )

    plt.title("Monthly Spending")
    plt.xlabel("Month")
    plt.ylabel("Amount (currency units)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("monthly_spending.png")
    plt.close()

    print("Charts saved successfully!")


def create_summary(
    df,
    skipped,
    monthly_totals,
    category_totals,
    largest_expenses
):
    """Write an automatic expense summary to a text file."""

    with open("expense_summary.txt", "w", encoding="utf-8") as file:

        file.write("MONTHLY EXPENSE REPORT\n")
        file.write("======================\n\n")

        file.write(f"Valid records: {len(df)}\n")
        file.write(f"Skipped records: {skipped}\n\n")

        file.write("MONTHLY TOTALS\n")

        for month, total in monthly_totals.items():
            file.write(f"{month}: {total:.2f}\n")

        file.write("\nCATEGORY TOTALS\n")

        for category, total in category_totals.items():
            file.write(f"{category}: {total:.2f}\n")

        file.write("\nTOP 3 EXPENSES EACH MONTH\n")

        for month, expenses in largest_expenses.items():
            file.write(f"\n{month}\n")

            for _, row in expenses.iterrows():
                file.write(
                    f"{row['date'].date()} | "
                    f"{row['category']} | "
                    f"{row['amount']:.2f} | "
                    f"{row['note']}\n"
                )

    print("Summary saved to expense_summary.txt")


def main():
    """Run the complete expense report automation."""

    if len(sys.argv) != 2:
        print("Usage: python expense_report.py <input.csv>")
        return

    filename = Path(sys.argv[1])

    if not filename.is_file():
        print(f"Error: File not found: {filename}")
        return

    try:
        df, skipped = load_and_clean_data(filename)

        if df.empty:
            print("No valid expense records found.")
            return

        monthly, categories, largest = calculate_statistics(df)

        print("\n========== EXPENSE REPORT ==========")
        print("Valid records:", len(df))
        print("Skipped records:", skipped)

        print("\nMonthly totals:")
        print(monthly)

        print("\nCategory totals:")
        print(categories)

        print("\nThree largest expenses per month:")

        for month, expenses in largest.items():
            print(f"\n{month}")
            print(
                expenses[["date", "category", "amount", "note"]]
                .to_string(index=False)
            )

        create_charts(monthly, categories)

        create_summary(
            df,
            skipped,
            monthly,
            categories,
            largest
        )

        print("\nExpense report completed successfully!")

    except (ValueError, OSError, pd.errors.ParserError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
