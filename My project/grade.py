import streamlit as st

st.set_page_config(page_title="Grade Calculator", page_icon="🎓")

st.title("🎓 Student Grade Calculator")
st.subheader("Welcome to Student Grade Calculator!")

name = st.text_input("Enter Student Name")

st.write("### Enter Your Subject Marks")

mark1 = st.number_input("Tamil", 0, 100, 0)
mark2 = st.number_input("English", 0, 100, 0)
mark3 = st.number_input("Maths", 0, 100, 0)
mark4 = st.number_input("Science", 0, 100, 0)
mark5 = st.number_input("Social science", 0, 100, 0)

if st.button("Calculate Result"):

    if name.strip() == "":
        st.warning("Please enter student name!")

    else:
        total = mark1 + mark2 + mark3 + mark4 + mark5
        average = total / 5

        st.success("Result Calculated Successfully!")

        st.write("### 📊 Student Result")
        st.write("Student Name:", name)
        st.write("Total Marks:", total, "/ 500")
        st.write("Average:", average)

        if average >= 90:
            st.success("Grade: A")
        elif average >= 75:
            st.success("Grade: B")
        elif average >= 50:
            st.info("Grade: C")
        else:
            st.error("Grade: Fail")