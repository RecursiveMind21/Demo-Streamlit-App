import streamlit as st
import pandas as pd 
import numpy as np

# st.title("Hello, StreamLit")

# name = st.text_input("Enter you name: ")
# if st.button("Greet"):
#     st.success(f"Hello, {name}!")


# df = pd.DataFrame(np.random.randn(10,2), columns=['A', 'B'])
# st.line_chart(df)
# st.bar_chart(df)

# st.sidebar.title("Navigation")
# st.image("https://via.placeholder.com/300", caption="Sample Image")
# st.video("https://www.youtube.com/watch?v=GBEkit0ZSDM")

# uplode_file = st.file_uploader("Uplode a CSV", type='csv')
# if uplode_file:
#     df = pd.read_csv(uplode_file)
#     st.dataframe(df)

# st.title("Text and Markdown Demo")
# st.header("This is the header")
# st.subheader("This is the subheader")
# st.markdown("**Bold**, *Italic*, `Code`, [Link](https://streamlit.io)")
# st.code("for i in range(S): print(i)", language="python")


# st.text_input("What's your name?")
# st.text_area("Write Something....")
# st.number_input("Pick a number: ",  min_value=0, max_value=100)
# st.slider("Choose a range: ", 0, 100)
# st.selectbox("Select a fruit ", ["Apple","Banana", "Cherry"])
# st.multiselect("Choose toppings: ", ["Cheese", "Tomato", "Olives"])

# options = st.radio("Pick OneP ", ["Show Chart", "Do Show Chart"])
# if(options == "Show Chart"):
#     st.write("Chart would appear here")
# else:
#     st.warning("Char would not appear")

# st.checkbox("I agree to the terms")

with st.form("login form"):
    username = st.text_input("username")
    pasword = st.text_input("password",type="password")
    submitted = st.form_submit_button("Login")

    if submitted :
        st.success(f"Welcome,{username} !")