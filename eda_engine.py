import numpy as np

class EDAEngine:
    def __init__(self, df):
        self.df = df

    def dataset_summary(self):
        return f"""
Dataset Overview
Rows: {self.df.shape[0]}
Columns: {self.df.shape[1]}
Types:
{self.df.dtypes}
"""

    def columns_info(self):
        return str(list(self.df.columns))

    def missing_values(self):
        return str(self.df.isnull().sum())

    def correlation(self):
        return str(self.df.corr(numeric_only=True))

    def distribution(self):
        desc = self.df.describe()
        return str(desc)

    def smart_insights(self):
        insights = []

        for col in self.df.select_dtypes(include=np.number).columns:
            if abs(self.df[col].skew()) > 1:
                insights.append(f"{col} is highly skewed")

        if not insights:
            insights.append("Dataset looks fairly balanced.")

        return "\n".join(insights)