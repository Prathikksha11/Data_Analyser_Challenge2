from eda_engine import EDAEngine
from nlp_parser import parse_query


class DataAgent:

    def __init__(self, df):
        self.df = df
        self.eda = EDAEngine(df)
        self.history = []

    def run(self, query):
        intent = parse_query(query)
        self.history.append(query)

        if intent == "summary":
            return self.eda.dataset_summary()

        elif intent == "columns":
            return self.eda.columns_info()

        elif intent == "target":
            return f"Target column is likely: {self.df.columns[-1]}"

        elif intent == "input_count":
            return f"Number of input features: {len(self.df.columns)-1}"

        elif intent == "missing":
            return self.eda.missing_values()

        elif intent == "correlation":
            return self.eda.correlation()

        elif intent == "distribution":
            return self.eda.distribution()

        elif intent == "history":
            return "\n".join(self.history)

        else:
            return self.eda.smart_insights()
        