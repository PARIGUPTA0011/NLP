import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from evaluator import evaluate_answer
from file_handler import read_txt, read_pdf
from feedback import generate_feedback   

st.title("🎓 AI Answer Evaluator")

# -------- IDEAL ANSWER --------
ideal_option = st.radio("Ideal Answer Input", ["Type", "Upload PDF"])
ideal = ""

if ideal_option == "Type":
    ideal = st.text_area("Enter Ideal Answer")

else:
    ideal_file = st.file_uploader("Upload Ideal Answer PDF", type=["pdf"])
    if ideal_file:
        ideal = read_pdf(ideal_file)
        if ideal.strip():
            st.success("Ideal Answer Loaded")
        else:
            st.error("PDF has no readable text!")

# -------- MODE --------
mode = st.radio("Select Mode", ["Single Student", "Class Evaluation"])

# ================================
# 🔹 SINGLE STUDENT MODE
# ================================
if mode == "Single Student":

    option = st.radio("Student Input", ["Type", "TXT", "PDF"])
    student_answer = ""

    if option == "Type":
        student_answer = st.text_area("Enter Student Answer")

    elif option == "TXT":
        file = st.file_uploader("Upload TXT", type=["txt"])
        if file:
            student_answer = read_txt(file)

    elif option == "PDF":
        file = st.file_uploader("Upload PDF", type=["pdf"])
        if file:
            student_answer = read_pdf(file)

    if st.button("Evaluate Student", key="eval_single"):

        if not ideal.strip():
            st.error("Ideal answer missing!")
        elif not student_answer.strip():
            st.error("Student answer missing!")
        else:
            res = evaluate_answer(ideal, student_answer)

            st.subheader("📊 Results")
            st.write("Marks:", res[0])
            st.write("Similarity:", res[1])
            st.write("Grammar Score:", res[2])
            st.write("Length Ratio:", res[3])
            st.write("Overlap:", res[4])
            st.write("Missing Keywords:", res[5])
            st.write("Grade:", res[6])
            st.success(res[7])

            # -------- VISUALS --------
            st.subheader("📈 Performance Graph")

            labels = ["Similarity", "Grammar", "Overlap", "Length"]
            values = [res[1], res[2], res[4], res[3]]

            fig, ax = plt.subplots()
            ax.bar(labels, values)
            ax.set_title("Performance Metrics")
            st.pyplot(fig)

            st.subheader("🎯 Marks Progress")
            st.progress(int(res[0] * 10))

            # -------- AI FEEDBACK --------
            st.subheader("🤖 AI Feedback")

            with st.spinner("Generating AI feedback..."):
                feedback = generate_feedback(ideal, student_answer)

            st.write(feedback)

# ================================
# 🔹 CLASS MODE
# ================================
else:

    file = st.file_uploader("Upload CSV (column = answer)", type=["csv"])

    if st.button("Evaluate Class", key="eval_class"):

        if not ideal.strip():
            st.error("Ideal answer missing!")
        elif not file:
            st.error("Please upload CSV file!")
        else:
            df = pd.read_csv(file)

            results = []
            for ans in df["answer"]:
                results.append(evaluate_answer(ideal, ans))

            df["Marks"] = [r[0] for r in results]
            df["Grade"] = [r[6] for r in results]

            st.subheader("📋 Results Table")
            st.dataframe(df)

            # -------- VISUALS --------
            st.subheader("📊 Class Analytics")

            # Histogram
            fig1, ax1 = plt.subplots()
            ax1.hist(df["Marks"], bins=5)
            ax1.set_title("Marks Distribution")
            st.pyplot(fig1)

            # Pie chart
            grade_counts = df["Grade"].value_counts()

            fig2, ax2 = plt.subplots()
            ax2.pie(grade_counts, labels=grade_counts.index, autopct='%1.1f%%')
            ax2.set_title("Grade Distribution")
            st.pyplot(fig2)

            st.download_button(
                "Download Results",
                df.to_csv(index=False),
                "results.csv",
                key="download_btn"
            )