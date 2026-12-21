import streamlit as st
from datetime import datetime
import pandas as pd
from database import fetch_expense_summary


def analytics_tab():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1))

    with col2:
        end_date = st.date_input("End Date", datetime(2024, 8, 5))

    if st.button("Get Analytics"):
        summary = fetch_expense_summary(
            start_date.strftime("%Y-%m-%d"),
            end_date.strftime("%Y-%m-%d"),
        )
        if not summary:
            st.info("No expenses found for the selected date range.")
            return

        total = sum(row["total"] for row in summary)
        data = {
            "Category": [row["category"] for row in summary],
            "Total": [row["total"] for row in summary],
            "Percentage": [
                (row["total"] / total * 100) if total else 0
                for row in summary
            ],
        }

        df = pd.DataFrame(data)
        df_sorted = df.sort_values(by="Percentage", ascending=False)

        st.title("Expense Breakdown By Category")

        st.bar_chart(data=df_sorted.set_index("Category")['Percentage'], width=0, height="content", use_container_width=True)

        df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)
        df_sorted["Percentage"] = df_sorted["Percentage"].map("{:.2f}".format)

        st.table(df_sorted)

