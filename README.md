# GO Transit GTFS Analysis

## Overview
This project analyzes GO Transit GTFS data to extract insights related to:
- Trips per route for a given service day
- Peak-hour stop arrivals
- Trip duration estimation per route

The analysis is implemented in Python using a modular, reusable structure.

## Data Source
GTFS data obtained from:
https://www.gotransit.com/en/partner-with-us/software-developers

## How to Run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
