# BikeShare analysis protocol

Use UCI Bike Sharing hour.csv. Check IDs, timestamps, ranges, duplicates and rental totals. Retain plausible peaks. Compare rentals per observed hour by hour, day type, weather, season, user type and year. Report group sizes and avoid causal claims.

Benchmark searches on ordered IDs and sorts on intact records. Include missing keys, both directions, different sizes and arrangements. Time only the operation. Verify with Python built-ins.

Predict cnt using calendar and weather only. Split by time at 80%, fit preprocessing on training data only, compare linear regression and a seeded random forest with MAE, RMSE and R² on the last 20%. Use the same model settings in the app. Do not claim live forecasts.
