import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import datetime

# 1. Simulated IoT Sensor Data
np.random.seed(42)

time = pd.date_range(start="2026-01-01", periods=50, freq='H')
temperature = np.random.normal(25, 5, 50)
humidity = np.random.normal(60, 10, 50)

df = pd.DataFrame({
    'Time': time,
    'Temperature': temperature,
    'Humidity': humidity
})

# 2. Analytics
df['Temp_Status'] = np.where(df['Temperature'] > 30, 'High', 'Normal')
df['Humidity_Status'] = np.where(df['Humidity'] > 70, 'High', 'Normal')

# Save CSV
df.to_csv("iot_data.csv", index=False)

# 3. Visualization
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(df['Time'], df['Temperature'], label='Temperature')
ax.plot(df['Time'], df['Humidity'], label='Humidity')

ax.set_title("IoT Sensor Data")
ax.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("iot_graph.png")

# 4. PDF Report
with PdfPages("iot_report.pdf") as pdf:

    # Page 1: Table
    fig1, ax = plt.subplots(figsize=(10, 4))
    ax.axis('off')

    table = ax.table(
        cellText=df.head(10).values,
        colLabels=df.columns,
        loc='center'
    )

    pdf.savefig(fig1)
    plt.close()

    # Page 2: Graph
    pdf.savefig(fig)
    plt.close()

print("✅ IoT Report Generated")