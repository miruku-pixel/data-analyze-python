import streamlit as st
import pandas as pd
import utils # Import our new helper file

st.set_page_config(page_title="Automated Report Generator", layout="wide")

st.title("📊 Automated Report Generator")
st.write("Welcome! Upload your dataset to get started.")

# Sidebar
st.sidebar.header("Options")
uploaded_file = st.sidebar.file_uploader("Upload CSV or Excel", type=["csv", "xlsx", "xls"])

if uploaded_file is not None:
    st.success("File uploaded successfully!")
    
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = utils.parse_complex_excel(uploaded_file)
        
        
        # --- 1. Filters (Sidebar) ---
        st.sidebar.markdown("---")
        st.sidebar.header("Filter Data")
        
        # Filter by Type
        all_types = sorted(df['Type'].astype(str).unique().tolist())
        selected_types = st.sidebar.multiselect("Transaction Type", all_types, default=all_types)
        
        # Apply Logic
        if selected_types:
            df = df[df['Type'].isin(selected_types)]
            
        # --- 2. Data Preview (Expander) ---
        with st.expander("🔎 View Raw Data Info"):
            st.write(f"Showing **{len(df)}** transactions")
            st.dataframe(df, use_container_width=True)
        
        # --- 3. Analysis Section ---
        st.markdown("---")
        st.header("📈 Data Analysis")
        
        metrics = utils.summarize_data(df)
        
        # KPI Cards
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Amount", f"${metrics['Total_Amount']:,.2f}")
        col2.metric("Transactions", metrics['Transaction_Count'])
        col3.metric("Average", f"${metrics['Average_Amount']:,.2f}")
        
        # Interactive Chart (Plotly)
        st.subheader("Revenue Trend")
        
        import plotly.express as px
        
        # Create a nice interactive bar chart
        fig = px.bar(
            metrics['By_Period'], 
            x='Period', 
            y='Amount',
            text_auto='.2s',
            title="Total Amount by Period",
            color='Amount',
            color_continuous_scale='Blues'
        )
        # Customize layout
        fig.update_layout(xaxis_title="Period", yaxis_title="Amount ($)")
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Line Chart (Daily Trend)
        st.subheader("Daily Activity (Line Chart)")
        fig_line = px.line(
            metrics['By_Date'], 
            x='Date', 
            y='Amount',
            markers=True,
            title="Daily Revenue Trend"
        )
        st.plotly_chart(fig_line, use_container_width=True)
        
        # --- NEW: Report Generation ---
        st.markdown("---")
        st.header("📄 Download Report")
        
        if st.button("Generate PDF Report"):
            with st.spinner("Generating PDF..."):
                pdf_bytes = utils.generate_pdf_report(df, metrics)
                
                st.download_button(
                    label="⬇️ Download PDF",
                    data=pdf_bytes,
                    file_name="financial_report.pdf",
                    mime="application/pdf"
                )

        
    except Exception as e:
        st.error(f"Error: {e}")
else:
    st.info("Please upload a file to proceed.")
