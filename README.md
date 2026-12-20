# BikeShare

Arslan Akishev and Gaukhar Bimaganbet · Algorithms and Programming

When should a bike-share operator check availability? Across 17,379 observed hours in Washington, DC, demand peaked at 17:00 on workdays and 13:00 on days off. The system recorded 3,292,679 rentals. Japanese scenery in the app and slides is illustrative.

## Run locally

Use Python 3.11 and run these commands from the project root or the extracted submission folder.

```text
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m streamlit run website/app.py
```

Use the local URL printed by Streamlit. For a notebook session run `python -m notebook` and open the .ipynb file. In Colab, upload just the notebook and run all cells with internet access. It downloads the original UCI hourly CSV if needed. Repository copies are in data/original.csv and data/cleaned.csv. The submitted app also reads BikeShare_dataset.csv directly from the extracted folder.

## Defense walkthrough

1. Show why a workday peak differs from a day off. Compare rental means, since group sizes differ.
2. Look up ID 15000, then missing ID 20000. Explain why filtering preserves the ID order needed by binary search.
3. Reverse 1,000 rows in Algorithm lab. Explain why insertion shifts grow quickly while merge splits the problem in half. Merge stops at one row or fewer.
4. Compare 08:00 and 17:00 under the same weather. These are historical scenarios. The model has no station inventory or live weather.
5. Open the PBIX in Power BI Desktop. Filter by year, season, day type or weather. The three severe hours are too few for a general rule.

## Deliverables

The repository has the executed project.ipynb, website source, data and deliverables folder. The submission ZIP uses BikeShare as the team prefix and includes both the slide PDF and editable PowerPoint. The dashboard embeds a snapshot of ten fields from the cleaned data.

## Source

Hadi Fanaee-T, [Bike Sharing](https://doi.org/10.24432/C5W894), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original hour.csv is unchanged. The cleaned file adds six fields. Current [UCI hourly definitions](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset) give °C = 47 × temp − 8 and winter as season 1. The legacy archive notes differ.

H. Fanaee-T and J. Gama, [Event labeling combining ensemble detectors and background knowledge](https://doi.org/10.1007/s13748-013-0040-3), Progress in Artificial Intelligence. The illustrations were generated for this project.
