import streamlit as st 
st.title("my webb")
name = st.text_input('what is your name? ')
if name: 
    st.write('welcome mr. ' + name)
    weight = st.text_input('please enter waight in kg: ')
    if weight:
        mass= float(weight)/9.8*1000
        st.write(mass)
        st.write('your mass is shown above')
        st.write('thank you mr. ' + name + ' for using our webb.')
        st.write('please visit again.')