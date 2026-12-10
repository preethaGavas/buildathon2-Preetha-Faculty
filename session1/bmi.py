import streamlit as st

# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered"
)

# --------------------------------
# Application Title
# --------------------------------

st.title("⚖️ BMI Calculator")
st.subheader("Calculate Your Body Mass Index")

st.write(
    "Enter your personal details below "
    "to calculate your BMI."
)

# --------------------------------
# User Input Section
# --------------------------------

name = st.text_input("Enter Your Name")

age = st.number_input(
    "Enter Your Age",
    min_value=2,
    max_value=120,
    value=25
)

gender = st.selectbox(
    "Select Gender",
    ["Male", "Female", "Other"]
)

height = st.number_input(
    "Enter Height (in cm)",
    min_value=50.0,
    max_value=250.0,
    value=170.0
)

weight = st.number_input(
    "Enter Weight (in kg)",
    min_value=10.0,
    max_value=300.0,
    value=65.0
)

# --------------------------------
# BMI Calculation
# --------------------------------

if st.button("Calculate BMI"):

    if name.strip() == "":
        st.error("Please enter your name.")

    else:

        # Convert height from cm to metres
        height_m = height / 100

        # BMI Formula
        bmi = weight / (height_m ** 2)

        # --------------------------------
        # BMI Classification
        # --------------------------------

        if bmi < 18.5:
            category = "Underweight"
            color = "blue"

        elif bmi < 25:
            category = "Normal Weight"
            color = "green"

        elif bmi < 30:
            category = "Overweight"
            color = "orange"

        else:
            category = "Obesity"
            color = "red"

        # --------------------------------
        # Display Results
        # --------------------------------

        st.success(f"Hello {name}!")

        st.metric(
            label="Your BMI",
            value=f"{bmi:.2f}"
        )

        if color == "blue":
            st.info(f"BMI Category: {category}")

        elif color == "green":
            st.success(f"BMI Category: {category}")

        elif color == "orange":
            st.warning(f"BMI Category: {category}")

        else:
            st.error(f"BMI Category: {category}")

        # --------------------------------
        # Display User Details
        # --------------------------------

        st.subheader("Your Details")

        st.write("Name:", name)
        st.write("Age:", age)
        st.write("Gender:", gender)
        st.write("Height:", height, "cm")
        st.write("Weight:", weight, "kg")

        # --------------------------------
        # BMI Reference Table
        # --------------------------------

        st.subheader("BMI Reference Chart")

        st.table({
            "BMI Range": [
                "Below 18.5",
                "18.5 - 24.9",
                "25 - 29.9",
                "30 and above"
            ],
            "Category": [
                "Underweight",
                "Normal Weight",
                "Overweight",
                "Obesity"
            ]
        })

        st.caption(
            "Note: BMI is a screening measure, "
            "not a diagnosis. Adult BMI categories "
            "are not suitable for children and teenagers."
        )

# --------------------------------
# Footer
# --------------------------------

st.divider()

st.caption(
    "BMI Calculator | Developed using Python and Streamlit"
)
