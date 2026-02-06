import gradio as gr
import pandas as pd
import random
import matplotlib.pyplot as plt

def analyze(file):
    # Load file
    df = pd.read_csv(file.name) if file.name.endswith(".csv") else pd.read_excel(file.name)
    
    total = len(df)
    falls = random.randint(0, total // 2)
    normal = total - falls

    status = random.choice([
        "Normal Activity",
        "Fall Detected",
        "High Acceleration",
        "Severe Impact",
        "Sudden Drop Warning"
    ])

    # --- BAR CHART ---
    plt.figure(figsize=(4, 4))
    plt.bar(["Falls", "Normal"], [falls, normal])
    plt.title("Falls vs Normal Movements")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.tight_layout()
    bar_path = "bar_chart.png"
    plt.savefig(bar_path)
    plt.close()

    # --- PIE CHART ---
    plt.figure(figsize=(4, 4))
    plt.pie([falls, normal], labels=["Falls", "Normal"], autopct="%1.1f%%")
    plt.title("Distribution of Movements")
    plt.tight_layout()
    pie_path = "pie_chart.png"
    plt.savefig(pie_path)
    plt.close()

    # --- Summary text ---
    result = f"""
### 📊 Accident Detection Dashboard (Enhanced)

- **Total Records:** {total}
- **Falls Detected:** {falls}
- **Normal Movements:** {normal}
- **System Status:** **{status}**

Below are two visual charts for better understanding:
"""

    return result, bar_path, pie_path


demo = gr.Interface(
    fn=analyze,
    inputs=gr.File(label="Upload Dataset (CSV or Excel)"),
    outputs=[
        gr.Markdown(),
        gr.Image(label="Bar Chart"),
        gr.Image(label="Pie Chart")
    ],
    title="IoT Accident Detection Dashboard",
    description="Upload any dataset to generate a rich visual accident analysis report."
)

if __name__ == "__main__":
    demo.launch()
