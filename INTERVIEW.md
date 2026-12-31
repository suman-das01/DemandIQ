# Explain DemandIQ

## Walkthrough

1. Start with the question “How much should each store order?”
2. Open example.json. Explain which data the user supplies.
3. Trace the request from app.py into engine.py. Supply one SKU, consecutive weekly units from oldest to newest, current stock and per-unit sale price and cost. At each cutoff after week six the engine predicts the next week using earlier values. It selects the lowest mean absolute error per store from four candidates. The chain total sums store forecasts.
4. Demonstrate one change. The sample projects 232 units across three stores with 15% uplift. Change uplift to zero to separate the event assumption from the historical trend.
5. Run python -m unittest -v and explain one boundary case from test_app.py.

## Design trade-off

Why a buffer? The positive part of the 90th percentile of underprediction errors hedges against shortages. It does not guarantee a service level. Selection MAE is optimistic because it is used to pick the winner.

## Next experiment

Reserve the final quarter as a separate evaluation set and simulate lead times, lost sales and spoilage.

## Practice in Bengali

প্রথমে নিজের ভাষায় সমস্যাটা বলো। তারপর একটি input বদলে output কীভাবে বদলাবে অনুমান করো। ফলাফল দেখে ব্যাখ্যা করো। কোন অংশ নিজে যাচাই করেছ আর কোন অংশে AI-এর সাহায্য নিয়েছ সেটাও বলো।
