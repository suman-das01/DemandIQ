# DemandIQ

**How much should each store order?** Backtest weekly demand and stress-test your next replenishment.

Python 3.12 · Flask · Local interactive demo · JSON export

## Try it

The sample projects 232 units across three stores with 15% uplift. Change uplift to zero to separate the event assumption from the historical trend.

```sh
python -m venv .venv
# Windows PowerShell activation is .venv\Scripts\Activate.ps1
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```

Open [the dashboard](http://127.0.0.1:8103/). Use Reset example to return to the demonstration data. No API key is required.

## How it works

```mermaid
flowchart TD
    A["Weekly sales"] --> B["Flask input checks"]
    B --> C["Rolling backtest"]
    C --> D["Order plan"]
    D --> E["Dashboard and JSON export"]
```

Supply one SKU, consecutive weekly units from oldest to newest, current stock and per-unit sale price and cost. At each cutoff after week six the engine predicts the next week using earlier values. It selects the lowest mean absolute error per store from four candidates. The chain total sums store forecasts.

## API

With the app running, send the supplied sample from a second terminal in the project folder.

```sh
curl -H "Content-Type: application/json" --data-binary @example.json http://127.0.0.1:8103/api/analyze
```

The response includes metrics, columns, rows and a note. Invalid fields return HTTP 400. The request limit is 5 MB. Use trusted examples locally. The service has no authentication.

## Container

```sh
docker build -t demandiq .
docker run --rm -p 127.0.0.1:8103:8103 demandiq
```

The GitHub Actions workflow runs unit tests and builds the container on push and pull requests. It does not publish an image.

## Scope and credits

Why a buffer? The positive part of the 90th percentile of underprediction errors hedges against shortages. It does not guarantee a service level. Selection MAE is optimistic because it is used to pick the winner.

[Interview notes](INTERVIEW.md) · [Example input](example.json) · [Related work](https://github.com/Nixtla/hierarchicalforecast)

Original educational implementation developed with AI assistance. The linked project is background reading. The runtime dependencies are listed in requirements.txt. Example data is fictional.
