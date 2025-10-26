

import streamlit as st

st.title("Different Input Types in Streamlit")

# Add a selectbox to the sidebar:
add_selectbox = st.sidebar.selectbox(
    'How would you like to be contacted?',
    ('Email', 'Home phone', 'Mobile phone')
)
st.write("You selected:", add_selectbox)

if add_selectbox == 'Email':
    #st.write("You selected to be contacted by Email.")
    st.write("Enter your email address:")
    email = st.text_input("Email:")
    st.write(f"Your email address is: {email}")
elif add_selectbox == 'Home phone':
    #st.write("You selected to be contacted by Home phone.")
    st.write("Enter your home phone number:")
    home_phone = st.number_input("Home Phone:") 
    #number input will not take any text data
    st.write(f"Your home phone number is: {home_phone}")
else:
    #st.write("You selected to be contacted by Mobile phone.")
    st.write("Enter your mobile phone number:")
    mobile_phone = st.number_input("Mobile Phone:")
    st.write(f"Your mobile phone number is: {mobile_phone}")


# Add a slider to the sidebar:
add_slider = st.sidebar.slider(
    'Select a range of values',
    0.0, 100.0, (25.0, 75.0)
)

# above selecbox was craeted in sidebar (st.sidebar.selectbox)
# we can also create a selectbox in the main page using st.selectbox

st.title("🏦 Streamlit ATM App")
choice = st.selectbox(
    'Which operation do you want to perform',
    ('Deposit', 'Withdraw', 'Check balance', 'Quit')
)

st.write("You selected:", choice)
# 
# balance = 0  # Initial balance        

if 'balance' not in st.session_state:
    st.session_state.balance = 0.0

if choice == 'Deposit':
    amount = st.number_input("Enter amount to deposit:")
    if st.button("Deposit"):
        st.session_state.balance += amount
        st.success(f"Deposited ${amount:.2f}")
        st.success(f"New balance is ${st.session_state.balance:.2f}.")


elif choice == 'Withdraw':
    amount = st.number_input("Enter amount to withdraw:")
    if st.button("Withdraw"):
        if amount > st.session_state.balance:
            st.error("Insufficient balance!")
        else:
            st.session_state.balance -= amount
            st.success(f"Withdrew ${amount:.2f}")
            st.success(f"New balance is ${st.session_state.balance:.2f}.")
elif choice == 'Check balance':
    st.info(f"Your current balance is ${st.session_state.balance:.2f}.")



