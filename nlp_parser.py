def parse_query(text):
    text = text.lower()

    # SUMMARY
    if any(word in text for word in ["summary","about dataset","what is this dataset","describe dataset"]):
        return "summary"

    # COLUMNS / FEATURES
    elif any(word in text for word in ["column","feature","fields","attributes"]):
        return "columns"

    # TARGET / LABEL
    elif any(word in text for word in ["label","target","output","y column"]):
        return "target"

    # INPUT FEATURES COUNT
    elif any(word in text for word in ["how many inputs","number of inputs","input columns"]):
        return "input_count"

    # MISSING VALUES
    elif any(word in text for word in ["missing","null","empty"]):
        return "missing"

    # CORRELATION
    elif "correlation" in text:
        return "correlation"

    # DISTRIBUTION
    elif any(word in text for word in ["distribution","stats","statistics"]):
        return "distribution"

    # HISTORY
    elif "history" in text:
        return "history"

    else:
        return "unknown"