import streamlit as st
st.set_page_config(
    page_title="Capital Project Tracker",
    page_icon= "add icon",
    layout="wide"
)

st.title("Capital Project Tracker")

st.write(
    "A simple application for monitoring "
    "capital projects, budgets and progress"
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page",
    ["Dashboard", "Projects", "Add Project"]
)

if page == "Dashboard":
    st.header("Project Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Projects", 12)
    col2.metric("Active Projects", 8)
    col3.metric("Completed Projects", 4)

elif page == "Projects":

    st.header("Project List")

    st.info("Project information will appear here.")

elif page == "Add Project":

    st.header("Add New Project")

    project_name = st.text_input("Project Name")

    budget = st.number_input(
        "Project Budget (£)",
        min_value=0
    )

    if st.button("Add Project"):
        if project_name.strip():
            st.success(
                f"Project '{project_name}' ebtered successfully."
            )
        else:
            st.warning("Please enter a project name.")



