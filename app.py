import streamlit as st
import matplotlib.pyplot as plt
from expense import Expense
import pandas as pd
import utils

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# --- SESSION STATE INITIALIZATION ---
if 'expenses' not in st.session_state:
    st.session_state['expenses'] = utils.load_expenses()

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.title("💸 Expense Tracker")
    st.markdown("---")
    
    # Navigation Menu
    selected = st.radio(
        "Navigate to:",
        ["🏠 Home", "📈 Dashboard", "➕ Add Expense", "📝 View History"],
        index=0
    )
    
    st.markdown("---")
    st.write("### 👥 Team Members")
    st.write("1. Ravi Patel")
    st.write("2. Rudra Usdadiya")
    st.write("3. Jadav Surbhi")
    st.markdown("---")
    st.info("💡 **Tip:** usage the menu above to switch between pages.")

# --- MAIN PAGE ROUTING ---

if selected == "🏠 Home":
    # --- HOME PAGE ---
    st.title("Welcome to the Expense Tracker App! 👋")
    st.markdown("""
    ### Manage your personal finances efficiently and effectively.
    
    This application allows you to:
    - **Track** your daily expenses with ease.
    - **Analyze** your spending habits with visual charts.
    - **Review** your transaction history.
    
    #### 🚀 Getting Started
    Use the sidebar menu to navigate to different sections of the application.
    
    - **📈 Dashboard**: View your total expenses and category-wise breakdown.
    - **➕ Add Expense**: Record a new transaction.
    - **📝 View History**: See a detailed list of all your past expenses.
    """)
    
    st.divider()
    
    # Quick Summary on Home Page
    total_expenses = len(st.session_state['expenses'])
    total_amount = utils.calculate_total(st.session_state['expenses'])
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Total Transactions Recorded", value=total_expenses)
    with col2:
        st.metric(label="Total Amount Spent", value=f"₹ {total_amount:,.2f}")

    st.info("Start tracking your expenses today to achieve your financial goals!")


elif selected == "📈 Dashboard":
    # --- DASHBOARD PAGE ---
    st.title("📊 Personal Expense Dashboard")
    st.markdown("Manage your finances with a **simple** yet **professional** interface.")
    
    st.header("Financial Overview")
    
    # Calculate Data using Helper Functions
    total_expense = utils.calculate_total(st.session_state['expenses'])
    category_data = utils.summarize_by_category(st.session_state['expenses'])
    
    # Metrics Section
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Expenses", f"₹ {total_expense:,.2f}", delta="Total Spent")
    with col2:
        st.metric("Transactions", len(st.session_state['expenses']), delta="Count")
    with col3:
        if len(st.session_state['expenses']) > 0:
            avg = total_expense / len(st.session_state['expenses'])
            st.metric("Average / Transaction", f"₹ {avg:,.2f}")
        else:
            st.metric("Average / Transaction", "₹ 0.00")
            
    st.divider()
    
    # CHARTS (Matplotlib Only)
    if category_data:
        # Create 3 columns for charts now (Donut, Bar, Histogram) or maybe 2 rows
        # Let's do 2 columns top (Donut, Bar) and 1 wide bottom (Histogram)
        c1, c2 = st.columns(2)
        
        # Common Styling for Dark Theme
        plt.rcParams.update({
            "text.color": "white",
            "axes.labelcolor": "white",
            "xtick.color": "white",
            "ytick.color": "white",
            "axes.edgecolor": "white"
        })
        
        # 1. Pie Chart
        with c1:
            st.subheader("Category Distribution")
            fig1, ax1 = plt.subplots(figsize=(5, 5))
            fig1.patch.set_alpha(0.0) # Transparent background
            
            # Data preparation
            labels = list(category_data.keys())
            sizes = list(category_data.values())
            colors = ['#ff9999','#66b3ff','#99ff99','#ffcc99', '#c2c2f0',"#1818e6", "#c4ce5a"]  # Custom colors for better aesthetics
            
            # Plotting
            wedges, texts, autotexts = ax1.pie(
                sizes, labels=labels, autopct='%1.1f%%',
                startangle=90, colors=colors, pctdistance=0.85,
                textprops={'fontsize': 10, 'weight': 'bold', 'color': 'white'}
            )
            
            # Draw circle for Donut Chart
            centre_circle = plt.Circle((0,0), 0.70, fc='none', edgecolor='none') # Transparent center
            fig1.gca().add_artist(centre_circle)
            
            ax1.axis('equal')  
            st.pyplot(fig1)

        # 2. Bar Chart
        with c2:
            st.subheader("Expenses by Category")
            fig2, ax2 = plt.subplots(figsize=(5, 4))
            fig2.patch.set_alpha(0.0)
            ax2.patch.set_alpha(0.0)
            
            categories = list(category_data.keys())
            amounts = list(category_data.values())
            
            # Bar Plot
            bars = ax2.bar(categories, amounts, color='#4CAF50')
            ax2.set_ylabel('Amount (₹)', fontsize=10, color='white')
            ax2.set_xlabel('Category', fontsize=10, color='white')
            ax2.set_facecolor("none") # Ensure plot area is transparent
            
            # Remove top and right spines
            ax2.spines['top'].set_visible(False)
            ax2.spines['right'].set_visible(False)
            ax2.spines['bottom'].set_color('white')
            ax2.spines['left'].set_color('white')
            
            # Grid
            ax2.yaxis.grid(True, linestyle='--', alpha=0.3, color='white')
            
            # Values on top
            for bar in bars:
                height = bar.get_height()
                ax2.text(bar.get_x() + bar.get_width()/2., height,
                        f'{height:.0f}',
                        ha='center', va='bottom', fontsize=9, color='white')
            
            fig2.tight_layout()
            st.pyplot(fig2)

        st.divider()
        
        # 3. Histogram (Expense Amount Distribution)
        st.subheader("Expense Distribution (Histogram)")
        
        # Get all amounts
        all_amounts = [e['amount'] for e in st.session_state['expenses']]
        
        fig3, ax3 = plt.subplots(figsize=(8, 4))
        fig3.patch.set_alpha(0.0)
        ax3.patch.set_alpha(0.0)
        
        # Histogram
        ax3.hist(all_amounts, bins=10, color='#66b3ff', edgecolor='white', alpha=0.7)
        ax3.set_title("Frequency of Expense Amounts", color='white')
        ax3.set_xlabel("Amount (₹)", color='white')
        ax3.set_ylabel("Frequency", color='white')
        
        # Styling axes
        ax3.spines['top'].set_visible(False)
        ax3.spines['right'].set_visible(False)
        ax3.spines['bottom'].set_color('white')
        ax3.spines['left'].set_color('white')
        ax3.tick_params(axis='x', colors='white')
        ax3.tick_params(axis='y', colors='white')
        ax3.yaxis.grid(True, linestyle='--', alpha=0.3, color='white')

        st.pyplot(fig3)
            
    else:
        st.info("No data available to display charts. Add some expenses first!")


elif selected == "➕ Add Expense":
    # --- ADD EXPENSE PAGE ---
    st.title("➕ Add New Expense")
    st.markdown("Record your daily transactions here.")
    
    with st.form("expense_form", clear_on_submit=True):
        col_a, col_b = st.columns(2)
        with col_a:
            date = st.date_input("Date")
            category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Education", "Other"])
            student_name = st.selectbox("Paid By", ["Ravi Patel", "Rudra Usdadiya", "Jadav Surbhi"])
        with col_b:
            amount = st.number_input("Amount (₹)", min_value=0.0, step=10.0)
            description = st.text_input("Description (Optional)")
            
        submitted = st.form_submit_button("Add Expense")
        
        if submitted:
            if amount > 0:
                # 1. Create Object
                new_expense_obj = Expense(date, category, amount, description, student_name)
                
                # 2. Convert to Dictionary (as per requirement: "list of dictionaries")
                expense_dict = new_expense_obj.to_dict()
                
                # 3. Add to Session State
                st.session_state['expenses'].append(expense_dict)
                
                # 4. Save to File
                utils.save_expenses(st.session_state['expenses'])
                
                st.success("Expense added successfully!")
            else:
                st.error("Amount must be greater than 0.")


elif selected == "📝 View History":
    # --- VIEW HISTORY PAGE ---
    st.title("📝 Transaction History")
    st.markdown("View and manage your past expenses.")
    
    # Displaying as an interactive table with checkboxes for deletion
    # Convert to DataFrame
    df = pd.DataFrame(st.session_state['expenses'])
    
    # Add a column for selection/deletion if not empty
    if not df.empty:
        df["Delete"] = False
        
        # Use data_editor to allow checkbox interaction
        edited_df = st.data_editor(
            df,
            column_config={
                "Delete": st.column_config.CheckboxColumn(
                    "Delete",
                    help="Select to delete this expense",
                    default=False,
                ),
                "amount": st.column_config.NumberColumn(
                    "Amount",
                    help="The expense amount",
                    format="₹ %.2f",
                ),
                "date": st.column_config.DateColumn(
                    "Date",
                    format="YYYY-MM-DD",
                ),
                "student_name": st.column_config.TextColumn("Name"),
            },
            disabled=["date", "category", "amount", "description", "student_name"], # Disable editing other columns
            hide_index=True,
            key="expense_editor",
            use_container_width=True
        )
        
        # Detect changes (which rows are marked for deletion)
        if not edited_df.equals(df):
            # Filter rows where Delete is True
            to_keep = edited_df[edited_df["Delete"] == False]
            
            # Check if deletion happened
            if len(to_keep) < len(df):
                # We need to update session state based on the remaining data (excluding the "Delete" column)
                # Convert back to list of dicts, dropping the 'Delete' column
                updated_expenses = to_keep.drop(columns=["Delete"]).to_dict('records')
                
                st.session_state['expenses'] = updated_expenses
                utils.save_expenses(st.session_state['expenses'])
                st.rerun()
        
        # Option to clear
        if st.button("Clear All Data", type="primary"):
            st.session_state['expenses'] = []
            utils.save_expenses([]) # Clear file
            st.rerun()
    else:
        st.info("No expenses recorded yet. Go to 'Add Expense' to get started!")
