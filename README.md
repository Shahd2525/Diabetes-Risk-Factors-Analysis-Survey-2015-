Project Description

This project analyzes survey data collected in 2015 from around 70,000 participants to study the factors associated with being diagnosed with diabetes. Since working with the full dataset can be computationally heavy, a sample of 12,000 records is taken for analysis.

The notebook mainly focuses on Exploratory Data Analysis (EDA) and data preprocessing steps, with visualizations to better understand the data distribution and relationships between health-related variables.

Key Steps in the Project

Data Loading & Sampling

Load the dataset (diabetes.csv) into a pandas DataFrame.

Randomly sample 12,000 records to simplify the analysis.

Data Exploration

Check the dataset shape, columns, and unique values.

Inspect for missing values.

Explore distributions of key features such as BMI, mental health days, and physical health days.

Data Visualization

Use Plotly, Seaborn, and Matplotlib to create histograms, boxplots, and categorical visualizations.

Visualize distributions of BMI, mental health, and physical health metrics.

Outlier Handling

Define an IQR-based method to cap outliers in continuous variables.

Categorical Mapping

Convert numerical encodings (e.g., Sex: 0 = Female, 1 = Male) into more interpretable categorical labels for visualization.

Goal of the Project

The aim of this analysis is to identify and visualize potential risk factors that influence the likelihood of being diagnosed with diabetes.
By exploring health-related indicators such as BMI, physical health, and mental health, the project provides insights that can help guide predictive modeling or public health recommendations in later stages.
