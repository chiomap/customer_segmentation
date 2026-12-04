import streamlit as st
import pickle
import numpy as np

# Load the frozen model
kmeans = pickle.load(open('kmeans_model.pkl','rb'))

st.title("Mall Customer Segment Finder")

st.write("Type a customer's Income and Spending, and I will tell you his group.")

# 1. The 2 boxes
income = st.number_input("Annual Income (1-100$)", min_value=0, max_value=200, value=50)
spending = st.number_input("Spending Score (1-100)", min_value=1, max_value=100, value=50)

# 2. The button
if st.button("Predict Group"):
    new_customer = np.array([[income, spending]])
    cluster = kmeans.predict(new_customer)[0]

    # Choose colour and name for each cluster
    if cluster == 0:
        color = "red"
        title = "Cluster 0 - RED: Average Customer"
        advice = "Normal income, normal spending. Keep them happy."
    elif cluster == 1:
        color = "blue"
        title = "Cluster 1 - BLUE: Rich and Love to Spend - BEST Customer!"
        advice = "Give VIP discount and new fashion."
    elif cluster == 2:
        color = "green"
        title = "Cluster 2 - GREEN: Poor but Love to Spend"
        advice = "Give small discounts, they will buy a lot."
    elif cluster == 3:
        color = "purple"
        title = "Cluster 3 - PURPLE: Rich but Stingy"
        advice = "Give special offer to make them start spending."
    else:
        color = "orange"
        title = "Cluster 4 - ORANGE: Poor and Careful"
        advice = "Give cheap, good value products."

    # Show a box with that colour
    st.markdown(
        f"""
        <div style="background-color:{color}; padding:20px; border-radius:10px; color:white; font-size:20px; font-weight:bold;">
        {title}
        </div>
        """,
        unsafe_allow_html=True
    )
    st.write(advice)