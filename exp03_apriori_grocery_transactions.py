Aim

To implement the Apriori Algorithm on Grocery Transaction Data (T1 to T10) to find frequent itemsets and generate association rules based on minimum support and confidence.

Theory – Apriori Algorithm

The Apriori Algorithm is a data mining algorithm used to find frequently purchased items in a transaction dataset. It helps to identify which items are commonly bought together by customers.

It is mainly used in **Market Basket Analysis**. For example, if customers frequently buy Milk and Bread together, a shopkeeper can use this information to arrange products or provide offers.

The Apriori Algorithm uses the following important terms:

1. **Transaction:** A group of items purchased together by a customer.
2. **Support:** It shows how frequently an item or group of items appears in all transactions.
3. **Confidence:** It shows how often the second item is purchased when the first item is purchased.
4. **Lift:** It shows the strength of the relationship between two items.
5. **Frequent Itemset:** A group of items that appears frequently in the transactions.
6. **Association Rules:** Rules that show relationships between items, such as Milk → Bread.

In this program, 10 grocery transactions (T1 to T10) are used. First, the transactions are converted into a Boolean format using `TransactionEncoder`. Then, the Apriori Algorithm is applied with a minimum support of 0.3 to find frequent itemsets. Finally, association rules are generated using a minimum confidence of 0.6.

The `mlxtend` library is used to implement the Apriori Algorithm and generate association rules.

Algorithm

1. Start.
2. Import the required libraries.
3. Create a list of 10 grocery transactions (T1 to T10).
4. Convert the transactions into Boolean format using `TransactionEncoder`.
5. Create a DataFrame from the encoded transactions.
6. Apply the Apriori Algorithm with minimum support of 0.3.
7. Find and display all frequent itemsets.
8. Generate association rules with minimum confidence of 0.6.
9. Calculate support, confidence, and lift for the rules.
10. Display the generated association rules.
11. Stop.

Program: 

# Question 3: Apriori Algorithm on Grocery Transaction Data (T1 - T10)
# Install libraries if needed: pip install pandas mlxtend

import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

# Step 1: Transactions given in the question paper (T1 to T10)
transactions = [
    ["Milk", "Bread", "Butter"],          # T1
    ["Bread", "Butter"],                  # T2
    ["Milk", "Bread"],                    # T3
    ["Milk", "Bread", "Butter", "Eggs"],  # T4
    ["Bread", "Eggs"],                    # T5
    ["Milk", "Butter"],                   # T6
    ["Milk", "Bread", "Butter"],          # T7
    ["Bread", "Butter", "Eggs"],          # T8
    ["Milk", "Bread", "Eggs"],            # T9
    ["Milk", "Bread", "Butter"]           # T10
]

# Step 2: Convert transactions into one-hot encoded Boolean DataFrame
te = TransactionEncoder()
te_array = te.fit(transactions).transform(transactions)
df = pd.DataFrame(te_array, columns=te.columns_, index=[f"T{i}" for i in range(1, 11)])

print("Transaction Dataset (One-Hot Encoded):")
print(df)

# Step 3: Apply Apriori algorithm (min_support = 0.3)
frequent_itemsets = apriori(df, min_support=0.3, use_colnames=True)
frequent_itemsets = frequent_itemsets.sort_values(by="support", ascending=False)
print("\nFrequent Itemsets (min_support = 0.3):")
print(frequent_itemsets.to_string(index=False))

# Step 4: Generate Association Rules (min_confidence = 0.6)
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.6)
rules = rules.sort_values(by=["confidence", "lift"], ascending=False)

print("\nAssociation Rules (min_confidence = 0.6):")
print(rules[["antecedents", "consequents", "support", "confidence", "lift"]].to_string(index=False))

Conclusion

In this practical, we successfully implemented the Apriori Algorithm on grocery transaction data. We identified frequent itemsets and generated association rules using minimum support of 0.3 and minimum confidence of 0.6. This helps to understand which grocery items are frequently purchased together by customers.
