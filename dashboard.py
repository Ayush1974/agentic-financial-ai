import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Agentic Transaction AI", layout="wide")
st.title("💰 Agentic Transaction AI Dashboard")

API_URL = "http://127.0.0.1:8000/ask"

query = st.text_input("🔎 Ask about your transactions")

if st.button("Ask") and query:
    with st.spinner("Analyzing transactions..."):
        try:
            response = requests.post(API_URL, json={"question": query}, timeout=300)

            if response.status_code == 200:
                answer = response.json().get("answer", "")

                # ---- Example parsed values (replace with real parser later) ----
                expenses_data = {
                    "Food": 450,
                    "Shopping": 1200,
                    "Transport": 300,
                    "Utilities": 2200
                }
                income = 50000
                total_expense = sum(expenses_data.values())
                savings = income - total_expense

                # ---- Layout ----
                col1, col2 = st.columns(2)

                with col1:
                    st.subheader("📊 Expense Breakdown")
                    df = pd.DataFrame(
                        list(expenses_data.items()),
                        columns=["Category", "Amount"]
                    )
                    st.dataframe(df, use_container_width=True)

                    st.markdown(f"""
                    **Total Expense:** ₹{total_expense:,.2f}  
                    **Total Income:** ₹{income:,.2f}  
                    **Savings:** ₹{savings:,.2f}
                    """)

                with col2:
                    st.subheader("📈 Expense Visualization")

                    # Bar Chart
                    fig_bar = plt.figure()
                    plt.bar(expenses_data.keys(), expenses_data.values())
                    plt.xlabel("Category")
                    plt.ylabel("Amount (₹)")
                    plt.title("Expenses by Category")
                    st.pyplot(fig_bar)

                    # Pie Chart
                    fig_pie = plt.figure()
                    plt.pie(
                        expenses_data.values(),
                        labels=expenses_data.keys(),
                        autopct="%1.1f%%"
                    )
                    plt.title("Expense Distribution")
                    st.pyplot(fig_pie)

                st.subheader("🧠 AI Summary")
                st.success(answer)

            else:
                st.error(f"API Error {response.status_code}: {response.text}")

        except Exception as e:
            st.error(f"Connection Error: {str(e)}")