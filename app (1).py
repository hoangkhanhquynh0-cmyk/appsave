import math
import streamlit as st

st.set_page_config(page_title='Pinky Savings', page_icon='🌸', layout='centered')
st.markdown('''<style>
.stApp {background: linear-gradient(135deg,#fff0f6,#f9efff);}
[data-testid="stMetric"] {background:#fff8fc;border:1px solid #f1c5dc;border-radius:18px;padding:16px;}
.stButton button {border-radius:24px;}
</style>''', unsafe_allow_html=True)
st.title('🌸 Pinky Savings')
st.caption('Little savings, big dreams ♡')
# Optional real authentication using Streamlit OIDC.
if 'auth' in st.secrets:
    if not st.user.is_logged_in:
        st.button('Log in with Google', on_click=st.login)
    else:
        st.sidebar.write('Signed in')
        st.sidebar.button('Log out', on_click=st.logout)
else:
    st.caption('Guest mode · Login is available after OIDC configuration.')

p = st.number_input('Amount of money (VND)', min_value=0, max_value=10**15, value=100_000_000, step=1_000_000)
deposit = st.radio('Deposit type', ['Term deposit','Non-term deposit'], horizontal=True)
nonterm = deposit == 'Non-term deposit'
m = st.number_input('Duration (months)', min_value=1, max_value=600, value=12)
rate = 0.5 if nonterm else st.number_input('Current annual interest rate (%)', min_value=0.0, max_value=100.0, value=5.5, step=0.1)
if nonterm:
    st.info('Non-term annual interest rate: 0.5%')
kind = 'Simple interest' if nonterm else st.radio('Interest calculation', ['Simple interest','Compound interest'], horizontal=True)
compound = kind == 'Compound interest'
end = 'Receive interest at the end of term'
monthly = 'Receive monthly interest'
begin = 'Receive interest at the beginning of term'
if compound or nonterm:
    payment = end
    st.caption('Interest is retained until the end of the selected duration.')
else:
    payment = st.radio('Interest payment method', [monthly,end,begin], index=1)
r = rate / 100
interest = p * math.expm1(m * math.log1p(r/12)) if compound else p*r*m/12
money = lambda x: f'{x:,.0f} VND'
st.divider()
st.subheader('♡ Your savings results')
st.metric('Total received · principal + interest', money(p+interest))
a,b = st.columns(2)
a.metric('Principal', money(p))
b.metric('Interest earned', money(interest))
if payment == monthly:
    st.write('Monthly interest:', money(interest/m))
    st.write('Final month payment (principal + last interest):', money(p+interest/m))
elif payment == begin:
    st.write('Interest received at the beginning:', money(interest))
    st.write('Principal returned at maturity:', money(p))
else:
    st.write('Amount received at the end:', money(p+interest))
st.bar_chart({'Principal and interest (VND)': [p,interest]}, horizontal=True)
st.caption('Illustrative calculation: months/12, monthly compounding, constant nominal annual rate. Upfront and monthly interest use the entered payout-specific rate; no reinvestment. Non-term rate is an assumed 0.5%. Actual bank terms and day-count rules may differ. No real transactions or account balances are accessed.')
