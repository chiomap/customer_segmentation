# Mall Customer Segmentation

## 1. What Is This Project?
This project divides 200 mall customers into 5 different groups based on their Annual Income and Spending Score. This helps the mall know which customers to give discount to, and which customers are the best.

We used **Unsupervised Learning** with **K-Means Clustering**.

## 2. Dataset
- File: `Mall_Customers.csv` gotten from kaggle.com
- Total Customers: 200
- Features Used:
    - `Annual Income (k$)` - How much customer earns per year
    - `Spending Score (1-100)` - How much customer loves to spend

## 3. Steps We Followed
1.  **Load Data:** Read the CSV file with pandas.
2.  **Clean Data:** Check for missing values and remove duplicates.
3.  **Explore Data:** Draw graphs to see Income and Spending.
4.  **Find Best K:** Use the Elbow Method graph to find the bend. The bend was at K=5.
5.  **Train Model:** Use K-Means with `n_clusters=5` to divide customers.
6.  **Visualize:** Draw a coloured scatter plot with 5 colours.
7.  **Count:** Use `value_counts()` to see how many customers in each group.
8.  **Build App:** Build a Streamlit app to predict a new customer.

## 4. The 5 Clusters Found

| Cluster | Colour | Count | Name | Meaning |
| :--- | :--- | :--- | :--- | :--- |
| 0 | RED | 81 | Average Customer | Normal income, normal spending |
| 1 | BLUE | 39 | Rich and Love to Spend | BEST Customer - Give VIP discount |
| 2 | GREEN | 22 | Poor but Love to Spend | Give small discounts |
| 3 | PURPLE | 35 | Rich but Stingy | Give special offer |
| 4 | ORANGE | 23 | Poor and Careful | Give cheap, good value products |

Total = 81 + 39 + 22 + 35 + 23 = 200 customers

## 5. Project Files
Mall-Customer-Segmentation/
├── app.py                  # Streamlit App
├── customer_segmentation.ipynb    #model
├── kmeans_model.pkl        # Saved / Frozen Model
├── Mall_Customers.csv      # Dataset
├── README.md               # This file
└── requirements.txt        # Libraries needed


## 6. How To Run This Project

### A. Install Libraries
    bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit

### B. Run The App
    bash 
python -m streamlit run app.py
Then open https://loan-approval-predictor-eswjnkezxcmrgtmhyktah6.streamlit.app/ in your browser.

C. Try It
Type Income = 80, Spending = 80 -> BLUE - BEST Customer
Type Income = 20, Spending = 20 -> ORANGE - Poor and Careful7. 

Tools Used
PythonPandas, NumPyMatplotlib, SeabornScikit-learn (K-Means)StreamlitVS Code8. Conclusion
We successfully divided 200 customers into 5 clear groups. The biggest group is Average Customers (81). The smallest group is Poor but Love to Spend (22). 
The mall can now use this app to quickly know any new customer's group and give the right offer.