import streamlit as st

# Streamlit is an open-source Python library for building interactive web apps using only Python. 
# It's ideal for creating dashboards, data-driven web apps, reporting tools and interactive
# user interfaces without needing HTML, CSS or JavaScript.


st.title("Hello, Streamlit!")
st.subheader("This is a subheader")
st.markdown("## This is a markdown header")
st.write("This is a simple web application using Streamlit.")  


st.button("Click me!")

# to create a text box
st.text_input("Enter some text:")
st.slider("Select a value:", 0, 100, 50)
st.checkbox("Check me!")

# dropdown menu-
user_input = st.selectbox("Choose an option:", ["Option 1", "Option 2", "Option 3"])
st.write(f"You have selected: {user_input}! Excellent choice")

st.radio("Pick one:", ["Choice A", "Choice B", "Choice C"])
st.date_input("Select a date:")
st.time_input("Select a time:")
st.file_uploader("Upload a file:")
st.color_picker("Pick a color:")
st.progress(70)
#   st.balloons()
st.map()
st.image("https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png", width=200)
st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
st.video("https://www.w3schools.com/html/mov_bbb.mp4")
st.code("print('Hello, Streamlit!')", language='python')

import pandas as pd
st.write("Here's our first attempt at using data to create a table:")
st.write(pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
}))

df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
})
st.dataframe(df)

st.table(df)

import numpy as np

chart_data = pd.DataFrame(
     np.random.randn(20, 3),
     columns=['a', 'b', 'c'])

st.line_chart(chart_data)
st.bar_chart(chart_data)
st.area_chart(chart_data)


# for multiple inputs like a form/ application
with st.form("user_form"):
    name = st.text_input("Name:")
    age = st.number_input("Age:", min_value=1, max_value=100)
    submitted = st.form_submit_button("Submit")

if submitted:
    st.write(f"Hello {name}, age {age}")


from PIL import Image  # Import Image from Pillow
img = Image.open("streamlit.png") # Open the image file
st.image(img, width=200) # Display the image with a specified width

# Create a multiselect box for choosing hobbies
hobbies = st.multiselect("Select Your Hobbies:", ['Dancing', 'Reading', 'Sports'])

# Display the number of selected hobbies
st.write("You selected", len(hobbies), "hobbies")


#st.toast("This is an experimental toast message!")