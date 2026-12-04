Aim

To implement the Apriori Algorithm on Mobile Accessories Transaction Data (T1 to T10) to find frequent itemsets and generate association rules.

Theory – Apriori Algorithm

The Apriori Algorithm is a data mining algorithm used to find frequently purchased items in a transaction dataset. It helps to identify which products are commonly purchased together by customers.

It is mainly used in **Market Basket Analysis**. For example, if customers frequently buy a Mobile and a Cover together, a shopkeeper can use this information to understand customer buying patterns.

The Apriori Algorithm uses the following important terms:

1. **Transaction:** A group of items purchased together by a customer.
2. **Support:** It shows how frequently an item or group of items appears in all transactions.
3. **Confidence:** It shows how often one item is purchased when another item is purchased.
4. **Lift:** It measures the strength of the relationship between two items.
5. **Frequent Itemset:** A group of items that appears frequently in the transactions.
6. **Association Rules:** Rules that show relationships between items, such as Mobile → Cover.

In this program, 10 mobile accessories transactions (T1 to T10) are used. First, inconsistent item names such as `Screen_Guard` and `Screen Guard` are converted into the same format. Then, the transactions are converted into Boolean format using `TransactionEncoder`.

After that, the Apriori Algorithm is applied with a minimum support of 0.3 to find frequent itemsets. Finally, association rules are generated using a minimum confidence of 0.6.

The `mlxtend` library is used to implement the Apriori Algorithm and generate association rules.

Algorithm

1. Start.
2. Import the required libraries.
3. Create a list of 10 mobile accessories transactions (T1 to T10).
4. Clean item names by replacing underscores with spaces.
5. Convert transactions into Boolean format using `TransactionEncoder`.
6. Create a DataFrame from the encoded transactions.
7. Apply the Apriori Algorithm with minimum support of 0.3.
8. Find and display frequent itemsets.
9. Generate association rules with minimum confidence of 0.6.
10. Calculate support, confidence, and lift.
11. Display the generated association rules.
12. Stop.

Program:
# Question 4: Apriori Algorithm on Mobile Accessories Transaction Data (T1 - T10)
# Install libraries if needed: pip install pandas mlxtend

import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

# Step 1: Raw transactions given in the question paper (T1 to T10)
raw_transactions = [
    ["Mobile", "Cover", "Screen Guard"],      # T1
    ["Mobile", "Earphones"],                  # T2
    ["Mobile", "Cover", "Charger"],           # T3
    ["Cover", "Screen_Guard", "Charger"],     # T4
    ["Mobile", "Cover", "Earphones"],         # T5
    ["Mobile", "Charger", "Screen_Guard"],    # T6
    ["Mobile", "Cover", "Charger"],           # T7
    ["Earphones", "Screen_Guard"],            # T8
    ["Mobile", "Cover", "Screen Guard"],      # T9
    ["Mobile", "Earphones", "Charger"]        # T10
]

# Step 2: Clean naming inconsistency ('Screen_Guard' -> 'Screen Guard')
transactions = [[item.replace("_", " ").strip() for item in t] for t in raw_transactions]

# Step 3: Convert transactions into one-hot encoded Boolean DataFrame
te = TransactionEncoder()
te_array = te.fit(transactions).transform(transactions)
df = pd.DataFrame(te_array, columns=te.columns_, index=[f"T{i}" for i in range(1, 11)])

print("Transaction Dataset (One-Hot Encoded):")
print(df)

# Step 4: Apply Apriori algorithm (min_support = 0.3)
frequent_itemsets = apriori(df, min_support=0.3, use_colnames=True)
frequent_itemsets = frequent_itemsets.sort_values(by="support", ascending=False)
print("\nFrequent Itemsets (min_support = 0.3):")
print(frequent_itemsets.to_string(index=False))

# Step 5: Generate Association Rules (min_confidence = 0.6)
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.6)
rules = rules.sort_values(by=["confidence", "lift"], ascending=False)

print("\nAssociation Rules (min_confidence = 0.6):")
print(rules[["antecedents", "consequents", "support", "confidence", "lift"]].to_string(index=False))

Conclusion:

In this practical, we successfully implemented the Apriori Algorithm on Mobile Accessories Transaction Data. We found frequent itemsets and generated association rules using minimum support of 0.3 and minimum confidence of 0.6. This helps us understand which mobile accessories are commonly purchased together by customers.
