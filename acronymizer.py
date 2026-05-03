import streamlit as st

st.title("Acronymizer")
st.write("Get the acronym of any phrase you want!")
user_text = st.text_input("Enter a phrase to acronymize:")

if st.button("Acronymize"):
    text = user_text.split()
    acronym = ''
    for word in text:
        acronym += word[0].upper()
    st.write(f"The acronym of '{user_text}' is: {acronym}")

# user_input = str(input("Enter a phrase to acronymize: "))

# text = user_input.split()

# a = ''

# for i in text:
#     a = a + i[0].upper()
# print(a)

