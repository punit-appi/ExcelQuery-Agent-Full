import matplotlib.pyplot as plt
import pandas as pd
import io, base64

# Simple placeholder agent
def answer_query(query: str):
    # Dummy: Always return a simple message and chart
    df = pd.DataFrame({
        "Category": ["A", "B", "C"],
        "Value": [10, 20, 30]
    })

    plt.figure()
    df.plot(x="Category", y="Value", kind="bar")
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode("utf-8")
    plt.close()

    return f"Dummy answer to query: {query}", img_base64
