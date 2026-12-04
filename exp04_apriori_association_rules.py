Experiment No. 4: Apply Apriori Algorithm to Find Association Rules in Transaction Data
1. AIM
To apply the Apriori algorithm to find frequent itemsets and association rules from transaction data.

2. THEORY
Apriori is an association rule mining algorithm used to find relationships between items in a transaction database.
It is commonly used in Market Basket Analysis to identify products that customers frequently purchase together.
Apriori Principle: If an itemset is frequent, all its non-empty subsets must also be frequent.

Important measures:
1. Support: Shows how frequently an item or itemset appears in transactions.
   
   Support(A) = Transactions containing A / Total transactions
2. Confidence: Shows how often B is purchased when A is purchased.
   
   Confidence(A → B) = Support(A ∪ B) / Support(A)
3. Lift: Measures the strength of the relationship between two items.
   
   Lift(A → B) = Confidence(A → B) / Support(B)
Lift interpretation:
- Lift greater than 1: Positive association.
- Lift equal to 1: Independent items.
- Lift less than 1: Negative association

3. ALGORITHM
1. Start.
2. Import Pandas and Apriori libraries.
3. Create a transaction dataset.
4. Convert transactions into Boolean format.
5. Calculate the support of individual items.
6. Remove items below minimum support.
7. Generate candidate itemsets.
8. Find frequent itemsets using Apriori.
9. Generate association rules.
10. Calculate support, confidence and lift.
11. Display the frequent itemsets and association rules.
12. Stop.

import pandas as pd

from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori
from mlxtend.frequent_patterns import association_rules

# Step 1: Create transactions
transactions = [
    ['Milk', 'Bread', 'Butter'],
    ['Bread', 'Butter'],
    ['Milk', 'Bread'],
    ['Milk', 'Butter'],
    ['Milk', 'Bread', 'Butter']
]

# Step 2: Convert into Boolean format
te = TransactionEncoder()

te_array = te.fit(transactions).transform(transactions)

df = pd.DataFrame(
    te_array,
    columns=te.columns_
)

print("Transaction Dataset:")
print(df)

# Step 3: Apply Apriori
frequent_itemsets = apriori(
    df,
    min_support=0.4,
    use_colnames=True
)

print("\nFrequent Itemsets:")
print(frequent_itemsets)

# Step 4: Generate association rules
rules = association_rules(
    frequent_itemsets,
    metric="confidence",
    min_threshold=0.6
)

print("\nAssociation Rules:")

print(rules[
    ['antecedents',
     'consequents',
     'support',
     'confidence',
     'lift']
])

#pip install pandas mlxtend

5. CONCLUSION
Successfully implemented the Apriori algorithm using Python. Identified frequent itemsets and generated association rules using minimum support and minimum confidence. Understood how Apriori helps identify customer purchasing patterns.
