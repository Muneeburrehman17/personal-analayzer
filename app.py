import streamlit as st
import pandas as pd
import json
from datetime import datetime, date
import plotly.express as px

# Page config
st.set_page_config(
    page_title="ProTask Manager",
    page_icon="📋",
    layout="wide"
)

# Initialize session state
if 'tasks' not in st.session_state:
    st.session_state.tasks = []
if 'expenses' not in st.session_state:
    st.session_state.expenses = []
if 'notes' not in st.session_state:
    st.session_state.notes = []

def main():
    st.title("🚀 ProTask Manager")
    st.markdown("*Professional Task & Life Management System*")
    
    # Sidebar navigation
    with st.sidebar:
        st.header("Navigation")
        page = st.selectbox("Select Page", 
                          ["📊 Dashboard", "✅ Tasks", "💰 Expenses", "📝 Notes"])
    
    if page == "📊 Dashboard":
        dashboard()
    elif page == "✅ Tasks":
        task_manager()
    elif page == "💰 Expenses":
        expense_tracker()
    elif page == "📝 Notes":
        notes_manager()

def dashboard():
    st.header("📊 Dashboard Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_tasks = len(st.session_state.tasks)
        st.metric("Total Tasks", total_tasks)
    
    with col2:
        completed_tasks = len([t for t in st.session_state.tasks if t['completed']])
        st.metric("Completed", completed_tasks)
    
    with col3:
        total_expenses = sum([e['amount'] for e in st.session_state.expenses])
        st.metric("Total Expenses", f"₹{total_expenses:,.0f}")
    
    with col4:
        total_notes = len(st.session_state.notes)
        st.metric("Notes", total_notes)
    
    # Recent activity
    st.subheader("📈 Recent Activity")
    
    if st.session_state.expenses:
        df_expenses = pd.DataFrame(st.session_state.expenses)
        fig = px.pie(df_expenses, values='amount', names='category', 
                    title="Expense Distribution")
        st.plotly_chart(fig, use_container_width=True)

def task_manager():
    st.header("✅ Task Manager")
    
    # Add new task
    with st.expander("➕ Add New Task"):
        col1, col2 = st.columns(2)
        with col1:
            task_title = st.text_input("Task Title")
            priority = st.selectbox("Priority", ["High", "Medium", "Low"])
        with col2:
            due_date = st.date_input("Due Date")
            category = st.selectbox("Category", ["Work", "Personal", "Health", "Learning"])
        
        if st.button("Add Task"):
            if task_title:
                new_task = {
                    'id': len(st.session_state.tasks) + 1,
                    'title': task_title,
                    'priority': priority,
                    'due_date': due_date.strftime('%Y-%m-%d'),
                    'category': category,
                    'completed': False,
                    'created_at': datetime.now().strftime('%Y-%m-%d %H:%M')
                }
                st.session_state.tasks.append(new_task)
                st.success("Task added successfully!")
                st.rerun()
    
    # Display tasks
    if st.session_state.tasks:
        st.subheader("📋 Your Tasks")
        
        for i, task in enumerate(st.session_state.tasks):
            with st.container():
                col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
                
                with col1:
                    if task['completed']:
                        st.markdown(f"~~{task['title']}~~ ✅")
                    else:
                        st.markdown(f"**{task['title']}**")
                    st.caption(f"Due: {task['due_date']} | {task['category']}")
                
                with col2:
                    priority_color = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
                    st.markdown(f"{priority_color[task['priority']]} {task['priority']}")
                
                with col3:
                    if st.button("✓", key=f"complete_{i}"):
                        st.session_state.tasks[i]['completed'] = True
                        st.rerun()
                
                with col4:
                    if st.button("🗑️", key=f"delete_{i}"):
                        st.session_state.tasks.pop(i)
                        st.rerun()
                
                st.divider()
    else:
        st.info("No tasks yet. Add your first task above!")

def expense_tracker():
    st.header("💰 Expense Tracker")
    
    # Add new expense
    with st.expander("➕ Add New Expense"):
        col1, col2 = st.columns(2)
        with col1:
            amount = st.number_input("Amount (₹)", min_value=0.0, step=1.0)
            category = st.selectbox("Category", 
                                  ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Other"])
        with col2:
            description = st.text_input("Description")
            expense_date = st.date_input("Date", value=date.today())
        
        if st.button("Add Expense"):
            if amount > 0:
                new_expense = {
                    'amount': amount,
                    'category': category,
                    'description': description,
                    'date': expense_date.strftime('%Y-%m-%d'),
                    'created_at': datetime.now().strftime('%Y-%m-%d %H:%M')
                }
                st.session_state.expenses.append(new_expense)
                st.success(f"Expense of ₹{amount} added!")
                st.rerun()
    
    # Display expenses
    if st.session_state.expenses:
        st.subheader("💳 Recent Expenses")
        
        df = pd.DataFrame(st.session_state.expenses)
        st.dataframe(df[['date', 'category', 'description', 'amount']], 
                    use_container_width=True)
        
        # Summary
        col1, col2 = st.columns(2)
        with col1:
            category_sum = df.groupby('category')['amount'].sum()
            st.bar_chart(category_sum)
        
        with col2:
            st.subheader("📊 Summary")
            for cat, total in category_sum.items():
                st.metric(cat, f"₹{total:,.0f}")

def notes_manager():
    st.header("📝 Notes Manager")
    
    # Add new note
    with st.expander("➕ Add New Note"):
        note_title = st.text_input("Note Title")
        note_content = st.text_area("Content", height=100)
        note_category = st.selectbox("Category", ["Personal", "Work", "Ideas", "Important"])
        
        if st.button("Save Note"):
            if note_title and note_content:
                new_note = {
                    'title': note_title,
                    'content': note_content,
                    'category': note_category,
                    'created_at': datetime.now().strftime('%Y-%m-%d %H:%M')
                }
                st.session_state.notes.append(new_note)
                st.success("Note saved!")
                st.rerun()
    
    # Display notes
    if st.session_state.notes:
        st.subheader("📚 Your Notes")
        
        for i, note in enumerate(st.session_state.notes):
            with st.expander(f"📄 {note['title']} ({note['category']})"):
                st.write(note['content'])
                st.caption(f"Created: {note['created_at']}")
                if st.button("Delete", key=f"note_del_{i}"):
                    st.session_state.notes.pop(i)
                    st.rerun()
    else:
        st.info("No notes yet. Create your first note above!")

if __name__ == "__main__":
    main()