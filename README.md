<!-- ============================================================ -->
<!--  DATA MINING & WAREHOUSING LAB — ANALYTICS CODEX             -->
<!--  Theme: Deep Navy #0B1220 · Electric Cyan #38BDF8 · Violet   -->
<!-- ============================================================ -->

<div align="center">

<!-- HERO BANNER (100% URL-SAFE) -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1220,35:0F2A43,70:3B2A7A,100:7C3AED&height=280&section=header&text=DMW%20LAB%20CODEX&fontSize=62&fontColor=FFFFFF&fontAlignY=38&desc=Data%20Mining%20and%20Warehousing%20%7C%20SQL%2C%20ETL%2C%20WEKA%20and%20Python&descSize=18&descAlignY=62&animation=twinkling" width="100%" alt="DMW Lab Codex" />

<!-- DYNAMIC TYPING HEADER -->
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=21&duration=2800&pause=900&color=38BDF8&center=true&vCenter=true&width=840&height=52&lines=Data+Warehousing:+Star+%26+Snowflake+Schemas+in+MySQL;ETL+Pipelines:+Pentaho+Data+Integration+%28Kettle%29+%26+SQL;Data+Mining:+Preprocessing%2C+Apriori%2C+K-Means+%26+WEKA;Capstone:+End-to-End+Wine+Cultivar+Mining+Dashboard" alt="Typing SVG" />

<br/>

<!-- METADATA BADGES -->
<p>
  <img src="https://img.shields.io/badge/ARCHITECT-Aditya_Prakash_Naik-0B1220?style=for-the-badge&logo=github&logoColor=38BDF8" alt="Architect" />
  <img src="https://img.shields.io/badge/STACK-SQL_%7C_Python_%7C_Pentaho_%7C_WEKA-0B1220?style=for-the-badge&logo=python&logoColor=38BDF8" alt="Stack" />
  <img src="https://img.shields.io/badge/EXPERIMENTS-8_Complete_Labs-7C3AED?style=for-the-badge&logo=databricks&logoColor=FFFFFF" alt="Experiments" />
</p>

<!-- DIRECT DOCUMENT ACCESS BUTTON -->
<p>
  <a href="./DMW_Lab_Experiments_1-8_Aim_and_Code.docx">
    <img src="https://img.shields.io/badge/ACCESS_COMPLETE_LAB_MANUAL-DOCX_CODEX-0F2A43?style=for-the-badge&labelColor=0B1220&logo=readthedocs&logoColor=38BDF8" alt="Access Lab Manual" />
  </a>
</p>

<!-- ANIMATED CYBER DIVIDER -->
<p>
  <img src="https://raw.githubusercontent.com/MRBG18/readme-ux-kit/master/assets/dividers/animated/unique_effects/divider_cyber_cycle.svg" width="100%" alt="Cyber divider" />
</p>

</div>

<!-- ============================================================ -->
<!--  01 · EXECUTIVE BRIEFING                                     -->
<!-- ============================================================ -->

<img src="https://capsule-render.vercel.app/api?type=soft&color=0:0B1220,100:3B2A7A&height=70&section=header&text=01%20%C2%B7%20EXECUTIVE%20BRIEFING&fontSize=26&fontColor=38BDF8&fontAlignY=52" width="100%" alt="01 Executive Briefing" />

<p>
  This repository houses the complete <b>Data Mining &amp; Warehousing (DMW) Lab</b> codex completed during the <b>Master of Computer Applications (MCA)</b> program at <b>D. Y. Patil International University, Akurdi, Pune</b>. Spanning <b>8 end-to-end practical experiments</b>, it bridges relational data warehousing (Star &amp; Snowflake schemas), visual ETL pipelines (Pentaho Kettle + MySQL), classic data mining algorithms (Apriori, J48, Naive Bayes, K-Means), model evaluation (Confusion Matrices &amp; ROC/AUC curves), and a capstone multi-technique <b>Wine Cultivar Analysis Dashboard</b>.
</p>

<!-- ============================================================ -->
<!--  02 · INTERACTIVE LAB SYLLABUS                               -->
<!-- ============================================================ -->

<img src="https://capsule-render.vercel.app/api?type=soft&color=0:0B1220,100:3B2A7A&height=70&section=header&text=02%20%C2%B7%20INTERACTIVE%20LAB%20SYLLABUS&fontSize=26&fontColor=60A5FA&fontAlignY=52" width="100%" alt="02 Interactive Lab Syllabus" />

*Click any module below to explore the data warehousing schemas, ETL steps, and ML pipelines.*

<details open>
  <summary><b>🗄️ <code>./execute module_01 --warehousing-and-etl</code> (Experiments 01 – 02)</b></summary>
  <table width="100%">
    <tr>
      <td width="50%" valign="top">
        <h4>Exp 01 — Star &amp; Snowflake Schemas (SQL)</h4>
        <p>Designed <code>Retail_Star</code> (denormalized dimensions) and <code>Retail_Snowflake</code> (normalized Category &amp; Location hierarchies) around <code>Fact_Sales</code> with analytical aggregation queries.</p>
      </td>
      <td width="50%" valign="top">
        <h4>Exp 02 — ETL Using Pentaho Kettle &amp; MySQL</h4>
        <p>Built an Extract-Transform-Load pipeline ingesting <code>employee.csv</code>, filtering records (<code>Salary &gt; 40000</code>) in Pentaho Spoon, and loading transformed output into MySQL <code>ETL_Database</code>.</p>
      </td>
    </tr>
  </table>
</details>

<details>
  <summary><b>🧹 <code>./execute module_02 --preprocessing-and-association</code> (Experiments 03 – 04)</b></summary>
  <table width="100%">
    <tr>
      <td width="50%" valign="top">
        <h4>Exp 03 — Data Preprocessing in Python</h4>
        <p>Cleaned raw datasets using mean/mode missing-value imputation, deduplication, <b>Label Encoding</b>, <b>Min-Max Normalization</b>, and <b>Z-Score Standardization</b>.</p>
      </td>
      <td width="50%" valign="top">
        <h4>Exp 04 — Apriori Association Rule Mining</h4>
        <p>Applied <code>mlxtend</code> <b>TransactionEncoder</b> and <b>Apriori</b> (<code>min_support=0.4</code>, <code>confidence &gt;= 0.6</code>) to discover frequent itemsets and high-lift retail rules.</p>
      </td>
    </tr>
  </table>
</details>

<details>
  <summary><b>🤖 <code>./execute module_03 --classification-and-clustering</code> (Experiments 05 – 07)</b></summary>
  <table width="100%">
    <tr>
      <td width="33%" valign="top">
        <h4>Exp 05 — WEKA Classification</h4>
        <p>Built and compared <b>J48 Decision Tree</b> and <b>Naive Bayes</b> classifiers on the Weather dataset in WEKA Explorer.</p>
      </td>
      <td width="33%" valign="top">
        <h4>Exp 06 — K-Means &amp; Elbow Method</h4>
        <p>Clustered standardized synthetic data into <code>K=4</code> groups, computed inertia across <code>K=1..9</code>, and plotted visualizations in Matplotlib &amp; Seaborn.</p>
      </td>
      <td width="33%" valign="top">
        <h4>Exp 07 — Confusion Matrix &amp; ROC</h4>
        <p>Benchmarked <b>Decision Tree</b> vs. <b>Gaussian Naive Bayes</b> on the Breast Cancer dataset using Confusion Matrix heatmaps, classification reports, and overlaid ROC/AUC curves.</p>
      </td>
    </tr>
  </table>
</details>

<details>
  <summary><b>🍷 <code>./execute module_04 --capstone-mini-project</code> (Experiment 08)</b></summary>
  <table width="100%">
    <tr>
      <td width="100%" valign="top">
        <h4>Exp 08 — Wine Cultivar Analysis Using Data Mining Techniques</h4>
        <p>Complete end-to-end mining workflow on the UCI <b>Wine Recognition</b> dataset: StandardScaler preprocessing, <b>K-Means (k=3)</b> with Silhouette Score, Adjusted Rand Index &amp; 2D PCA projection, <b>Apriori</b> association rules on quantile-binned chemical features, 3-model classification benchmark (<b>Decision Tree, Naive Bayes, Random Forest</b>) with micro-average ROC/AUC, and an automated <b>2×3 Visual Analytics Dashboard</b> (<code>dashboard.png</code>).</p>
      </td>
    </tr>
  </table>
</details>

<p align="center">
  <img src="https://raw.githubusercontent.com/MRBG18/readme-ux-kit/master/assets/dividers/animated/bars/divider_dual_energy_tracks.svg" width="100%" alt="Energy divider" />
</p>

<!-- ============================================================ -->
<!--  03 · EXPERIMENTS MATRIX                                     -->
<!-- ============================================================ -->

<img src="https://capsule-render.vercel.app/api?type=soft&color=0:0B1220,100:3B2A7A&height=70&section=header&text=03%20%C2%B7%20EXPERIMENTS%20MATRIX&fontSize=26&fontColor=A78BFA&fontAlignY=52" width="100%" alt="03 Experiments Matrix" />

| Exp | Topic | Tools & Libraries | Core Focus |
| :---: | :--- | :--- | :--- |
| **01** | Star & Snowflake Schema | MySQL / SQL | Fact & Dimension Modeling, Joins |
| **02** | ETL Pipeline | Pentaho Kettle (PDI), CSV, MySQL | Extract, Filter (`Salary > 40000`), Load |
| **03** | Data Preprocessing | Python, Pandas, NumPy, Scikit-Learn | Imputation, Encoding, Scaling |
| **04** | Association Rule Mining | Python, `mlxtend` | Apriori, Support, Confidence, Lift |
| **05** | Classification in WEKA | WEKA Explorer | J48 Decision Tree vs. Naive Bayes |
| **06** | K-Means Clustering | Scikit-Learn, Matplotlib, Seaborn | Centroids, Inertia, Elbow Method |
| **07** | Model Evaluation | Scikit-Learn, Seaborn | Confusion Matrix, ROC Curve, AUC |
| **08** | Wine Cultivar Mini Project | Scikit-Learn, `mlxtend`, PCA, Seaborn | Full Mining Pipeline + 6-Panel Dashboard |

<!-- ============================================================ -->
<!--  04 · QUICK START                                            -->
<!-- ============================================================ -->

<img src="https://capsule-render.vercel.app/api?type=soft&color=0:0B1220,100:3B2A7A&height=70&section=header&text=04%20%C2%B7%20QUICK%20START&fontSize=26&fontColor=C084FC&fontAlignY=52" width="100%" alt="04 Quick Start" />

```bash
# 1. Clone the repository
git clone [https://github.com/Adityanaik1818/DMW-Lab-Data-Mining-Warehousing.git](https://github.com/Adityanaik1818/DMW-Lab-Data-Mining-Warehousing.git)
cd DMW-Lab-Data-Mining-Warehousing

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Run any Python experiment (e.g., Final Wine Cultivar Dashboard)
python experiments/exp08_wine_cultivar_project.py
```

<!-- ============================================================ -->
<!--  FOOTER                                                      -->
<!-- ============================================================ -->

<div align="center">
  <br/>
  <code>&lt; Extract /&gt;</code> &nbsp;❖&nbsp; <code>&lt; Mine /&gt;</code> &nbsp;❖&nbsp; <code>&lt; Visualize /&gt;</code>
  <br/><br/>
  <b>Architected by <a href="https://github.com/Adityanaik1818">Aditya Prakash Naik</a></b> · <sub>MCA · D. Y. Patil International University, Pune</sub>
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1220,35:0F2A43,70:3B2A7A,100:7C3AED&height=120&section=footer&animation=twinkling" width="100%" alt="Footer" />
</div>
