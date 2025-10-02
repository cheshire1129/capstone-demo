import streamlit as st
import pandas as pd
import plotly.express as px

# CSV 불러오기
df = pd.read_csv("data.csv", delim_whitespace=True)

# Energy = CPU_Power + Memory_Power + Network_Power
df["Energy"] = df["CPU_Power"] + df["Memory_Power"] + df["Network_Power"]

# 색상 매핑
colors = {
    "Baseline": "black",
    "DVS": "blue",
    "Offloading": "green",
    "CO-DMO": "yellow",
    "CO-DMO-CT": "red"
}

# 1️⃣ Energy (Stacked Horizontal Bar)
fig1 = px.bar(
    df,
    x="Energy",          # 새로 만든 Energy 컬럼 사용
    y="Workload",
    color="Section",
    orientation="h",
    color_discrete_map=colors,
    barmode="stack",
    title="Total Energy (CPU+Memory+Network)"
)

st.plotly_chart(fig1, use_container_width=True)
# 2️⃣ Utilization (단순 Bar Chart)
fig2 = px.bar(
    df, 
    x="Workload", 
    y="Util", 
    color="Section", 
    color_discrete_map=colors,
    barmode="group",
    title="Utilization"
)
st.plotly_chart(fig2, use_container_width=True)

# 3️⃣ Offloading Ratio (Line Chart)
fig3 = px.line(
    df, 
    x="Workload", 
    y="Offloading_Ratio", 
    color="Section", 
    color_discrete_map=colors,
    title="Offloading Ratio"
)
st.plotly_chart(fig3, use_container_width=True)

# 4️⃣ CPU Frequency (Stacked Vertical Bar)
freq_df = df.melt(
    id_vars=["Workload","Section"], 
    value_vars=["CPU_Frequency_1","CPU_Frequency_0.5","CPU_Frequency_0.25","CPU_Frequency_0.125"], 
    var_name="Frequency", value_name="Value"
)
fig4 = px.bar(
    freq_df, 
    x="Workload", 
    y="Value", 
    color="Frequency", 
    barmode="stack",
    facet_col="Section", 
    title="CPU Frequency Distribution"
)
st.plotly_chart(fig4, use_container_width=True)
