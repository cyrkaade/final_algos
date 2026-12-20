from pathlib import Path
from time import perf_counter
import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

st.set_page_config(page_title="BikeShare • Hourly demand", page_icon="🚲", layout="wide")
here = Path(__file__).resolve().parent
st.markdown("""
<style>
.stApp {background: #fffaf6; color: #212847}
[data-testid="stSidebar"] {background: #f5e6ed; color: #272748}
[data-testid="stSidebar"] p, [data-testid="stCaptionContainer"] p {color: #39375a}
.stApp [data-testid="stMarkdownContainer"] > p {color: #272748}
[data-testid="stMetric"] {background: white; padding: 16px; border: 1px solid #efdce1; border-radius: 16px; color:#272748}
[data-testid="stMetric"] * {color:#272748}
.block-container {padding-top: 3.8rem; max-width: 1250px}
.stApp h1,.stApp h2,.stApp h3 {font-family: Georgia,serif; color: #282948}
[data-testid="stImage"] img {border-radius: 18px}
</style>
""", unsafe_allow_html=True)

def linear(rows, target):
    for i, row in enumerate(rows):
        if row["instant"] == target:
            return row, i + 1
    return None, len(rows)


def binary(rows, target):
    low, high = 0, len(rows) - 1
    checks = 0
    while low <= high:
        mid = (low + high) // 2
        value = rows[mid]["instant"]
        checks += 1
        if value == target:
            return rows[mid], checks
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return None, checks


def insertion(rows, key, reverse=False):
    a = rows.copy()
    checks = shifts = 0
    for i in range(1, len(a)):
        item = a[i]
        j = i
        while j > 0:
            checks += 1
            if reverse:
                ordered = a[j - 1][key] >= item[key]
            else:
                ordered = a[j - 1][key] <= item[key]
            if ordered:
                break
            a[j] = a[j - 1]
            shifts += 1
            j -= 1
        a[j] = item
    return a, checks, shifts


def merge(rows, key, reverse=False):
    if len(rows) < 2:
        return rows, 0, 0
    mid = len(rows) // 2
    left, c1, w1 = merge(rows[:mid], key, reverse)
    right, c2, w2 = merge(rows[mid:], key, reverse)
    checks = c1 + c2
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        checks += 1
        if reverse:
            take_left = left[i][key] >= right[j][key]
        else:
            take_left = left[i][key] <= right[j][key]
        if take_left:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result, checks, w1 + w2 + len(result)


@st.cache_data
def read_hours():
    source = here.parent / "data" / "cleaned.csv"
    if not source.exists():
        source = here.parent / "BikeShare_dataset.csv"
    return pd.read_csv(source)


@st.cache_resource
def train():
    hours = read_hours()
    columns = ["yr", "mnth", "hr", "workingday", "weathersit", "temp_c", "windspeed"]
    x = hours[columns]
    y = hours.cnt
    cut = int(len(hours) * 0.8)
    forest = RandomForestRegressor(n_estimators=60, random_state=42)
    forest.fit(x.iloc[:cut], y.iloc[:cut])
    prediction = forest.predict(x.iloc[cut:])
    return forest, mean_absolute_error(y.iloc[cut:], prediction), r2_score(y.iloc[cut:], prediction)


def chart(fig):
    fig.update_layout(height=345, margin=dict(l=12, r=18, b=10, t=48),
                      paper_bgcolor="white", plot_bgcolor="white", font_color="midnightblue",
                      legend_title_text="", hovermode="x unified")
    fig.update_yaxes(gridcolor="lavender")
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


df = read_hours()
palette = ["#376b99", "#c04868", "#527f77", "#725393"]
with st.sidebar:
    st.title("BikeShare")
    st.caption("CAPITAL BIKESHARE   /   2011–12")
    page = st.radio("Explore", ["Overview", "Patterns", "Data explorer", "Algorithm lab", "Predict demand"])
    if page in ["Overview", "Patterns", "Data explorer"]:
        st.divider()
        year = st.selectbox("Year", ["Both", "2011", "2012"])
        season = st.multiselect("Season", df.season_name.unique(), placeholder="All seasons")
        weather = st.multiselect("Weather", df.weather.unique(), placeholder="All conditions")
        if year != "Both":
            df = df[df.dteday.str.startswith(year)]
        if season:
            df = df[df.season_name.isin(season)]
        if weather:
            df = df[df.weather.isin(weather)]
        st.caption(f"{len(df):,} observed hours")
    st.divider()
    st.markdown("[Source · UCI Bike Sharing](https://doi.org/10.24432/C5W894)")
    st.caption("Arslan Akishev  ·  Gaukhar Bimaganbet")

if df.empty:
    st.warning("No hours match. Clear a season or weather filter.")
    st.stop()

if page == "Overview":
    st.image(str(here / "assets" / "spring.png"), use_column_width=True)
    st.title("When does the city ride?")
    st.write("Washington, DC · System-wide rentals per observed hour. Use the sidebar to compare conditions.")
    a, b, c = st.columns(3)
    peak = df.groupby("hr").cnt.mean().idxmax()
    a.metric("Total rentals", f"{df.cnt.sum():,}")
    b.metric("Mean per hour", f"{df.cnt.mean():.1f}")
    c.metric("Peak hour", f"{peak:02d}:00")
    hourly = df.groupby(["hr", "day_type"], as_index=False).cnt.mean()
    chart(px.line(hourly, x="hr", y="cnt", color="day_type", markers=True,
                  title="Daily rhythm", labels={"hr":"Hour of day", "cnt":"Mean rentals"},
                  color_discrete_sequence=palette))
    if len(df) < 24:
        st.warning("Very few hours match. Avoid planning from this sample alone.")
    else:
        st.info(f"Check bike availability before {peak:02d}:00, the busiest average hour in this selection.")

elif page == "Patterns":
    st.title("What changes demand?")
    st.write("Each bar or point averages the observed hours in that group. Select a chart to explore.")
    choice = st.selectbox("Compare", ["Month", "Season", "Weather", "Temperature", "Rider type"])
    if choice == "Rider type":
        groups = df.groupby("day_type", as_index=False)[["registered", "casual"]].mean()
        chart(px.bar(groups, x="day_type", y=["registered", "casual"], barmode="group",
                     labels={"day_type":"Day type","value":"Mean rentals"}, color_discrete_sequence=palette))
        st.dataframe(groups, hide_index=True)
    else:
        key = {"Month":"month", "Season":"season_name", "Weather":"weather", "Temperature":"band"}[choice]
        table = df.groupby(key).cnt.agg(["mean", "size"]).reset_index()
        label = "Temperature in °C · start of 5° band" if key == "band" else choice
        draw = px.line if key == "month" else px.bar
        chart(draw(table, x=key, y="mean", hover_data=["size"], color_discrete_sequence=palette,
                   labels={key:label,"mean":"Mean rentals","size":"Hours"}))
        st.dataframe(table.rename(columns={"size":"Observed hours", "mean":"Mean rentals"}), hide_index=True)
        if table["size"].min() < 10:
            st.warning("One or more groups have fewer than ten hours. Treat these averages cautiously.")
    st.caption("Full data · Summer averaged 236 rentals per hour versus 111 in winter. Plan extra checks in summer.")

elif page == "Data explorer":
    st.title("Find an hour")
    rows = df.to_dict("records")
    a, b = st.columns(2)
    target = a.number_input("Record ID", min_value=1, value=int(df.instant.iloc[0]), step=1)
    method = b.selectbox("Search method", ["Binary", "Linear"])
    search = binary if method == "Binary" else linear
    found, checks = search(rows, target)
    st.caption(f"{checks:,} ID checks in the filtered, ID-ordered data.")
    if found:
        st.success(f"{found['dteday']} at {found['hr']:02d}:00 · {found['cnt']} rentals · {found['temp_c']} °C")
    else:
        st.warning("No matching ID in this selection.")
    st.subheader("Rank the filtered records")
    label = st.selectbox("Merge sort by", ["Rentals", "Temperature"])
    key = "cnt" if label == "Rentals" else "temp_c"
    reverse = st.checkbox("Descending", True)
    ranked, checks, writes = merge(rows, key, reverse)
    table = pd.DataFrame(ranked)
    st.dataframe(table[["instant","dteday","hr","cnt","weather","temp_c","registered","casual"]], hide_index=True, use_container_width=True)
    st.download_button("Download sorted CSV", table.to_csv(index=False), "rides.csv", "text/csv")

elif page == "Algorithm lab":
    st.title("How much work does it take?")
    st.write("Try the first N hours. Times are single runs and depend on your computer.")
    n = st.select_slider("Number of records", [100, 250, 500, 1000, 2000], value=500)
    rows = df.head(n).to_dict("records")
    target = st.number_input("Find ID", min_value=1, value=500, step=1)
    order = st.radio("Sort input", ["Original", "Ordered", "Reversed"], horizontal=True)
    sample = rows
    if order != "Original":
        sample, _, _ = merge(rows, "cnt", order == "Reversed")
    scores = []
    for search in [linear, binary]:
        start = perf_counter()
        record, checks = search(rows, target)
        ms = (perf_counter() - start) * 1000
        scores.append([search.__name__, checks, ms, "Found" if record else "Missing"])
    for sort in [insertion, merge]:
        start = perf_counter()
        ranked, checks, moves = sort(sample, "cnt")
        ms = (perf_counter() - start) * 1000
        scores.append([sort.__name__, checks, ms, str(moves) + (" shifts" if sort == insertion else " writes")])
    results = pd.DataFrame(scores, columns=["Algorithm","Comparisons","Milliseconds","Result"])
    st.dataframe(results, hide_index=True, use_container_width=True)
    chart(px.bar(results, x="Algorithm", y="Comparisons", color="Algorithm", color_discrete_sequence=palette))
    st.caption("Search uses ascending IDs. Both sorts rank rentals from low to high. Insertion shifts and merge writes count different operations.")

else:
    st.title("Estimate hourly demand")
    st.write("Explore a historical scenario. These estimates cover the entire system, not a single station.")
    forest, mae, score = train()
    a, b = st.columns(2)
    year = a.selectbox("Year", [2011, 2012], index=1)
    month = a.slider("Month", 1, 12, 6)
    hour = a.slider("Hour", 0, 23, 17)
    work = a.checkbox("Working day", True)
    weather = b.selectbox("Conditions", ["Clear", "Mist", "Light rain/snow"])
    temp = b.slider("Temperature (°C)", -7, 39, 24)
    wind = b.slider("Wind speed (normalized)", 0.0, 0.85, 0.2, 0.01)
    if st.button("Estimate rentals", type="primary"):
        code = {"Clear":1, "Mist":2, "Light rain/snow":3}[weather]
        inputs = [year - 2011, month, hour, int(work), code, temp, wind]
        x = pd.DataFrame([inputs], columns=forest.feature_names_in_)
        demand = round(forest.predict(x)[0])
        st.metric("Expected rentals in one hour", demand)
        if demand > 281:
            st.info("Above the historical upper quartile. Check supply before this hour.")
        elif demand < 40:
            st.info("Below the lower quartile. Consider this hour for maintenance.")
        else:
            st.info("Within the middle half of historical demand. Check local stocks as usual.")
    st.caption(f"Random forest · Last 3,476 hours · MAE {mae:.1f} rentals · R² {score:.3f}. Unusual combinations can be unreliable.")
    weights = pd.DataFrame({"Input":["Year","Month","Hour","Workday","Weather","Temperature","Wind"], "Importance":forest.feature_importances_})
    chart(px.bar(weights, x="Input", y="Importance", title="What the forest used most", color_discrete_sequence=palette))
