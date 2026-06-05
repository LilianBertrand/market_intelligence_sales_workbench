# Market Intelligence Sales Workbench

## Overview

**Market Intelligence Sales Workbench** is a professional Python and Streamlit dashboard designed for Sales, Cross-Asset Sales, Sales Assistant, Global Markets and Structured Products roles.

The project converts market data into a structured Sales desk workflow:

1. market monitoring;
2. performance analytics;
3. risk-return diagnostics;
4. opportunity screening;
5. simplified client suitability;
6. product mapping;
7. watchlist and monitoring rules;
8. exportable analytics.

The objective is not to build a trading algorithm. The objective is to demonstrate the ability to prepare client discussions using data, risk indicators and clear commercial logic.

---

## Business Rationale

In a Sales role, technical market knowledge must be translated into a client-relevant discussion. This dashboard was designed around that exact workflow.

The tool helps identify which underlyings could be discussed with a client, which ones should remain under review, and which product families may be more appropriate depending on the client profile.

The project demonstrates:

- market understanding;
- multi-asset monitoring;
- risk-return analysis;
- client-oriented thinking;
- product awareness;
- Python automation;
- clear Sales desk communication.

---

## Key Features

### 1. Market Data and Multi-Asset Universe

The dashboard covers:

- equity indices;
- single stocks;
- commodities;
- FX pairs;
- digital assets.

Market data is retrieved with `yfinance`. If online data is unavailable, the dashboard falls back to synthetic demo data so that the interface remains testable.

### 2. Opportunity Screener

The screener ranks assets using a composite score based on:

- momentum;
- realized risk;
- maximum drawdown;
- trend configuration.

This makes the model transparent and easy to discuss in interviews.

### 3. Risk and Performance Analytics

The dashboard computes:

- one-day performance;
- one-week performance;
- one-month performance;
- three-month performance;
- six-month performance;
- year-to-date performance;
- annualized volatility;
- downside volatility;
- maximum drawdown;
- hit ratio over one month;
- skewness;
- kurtosis;
- trend based on moving averages.

### 4. Client Suitability

The dashboard includes three simplified client profiles:

- Conservative;
- Balanced;
- Growth.

Each asset is classified as:

- Eligible;
- Review;
- Restricted.

The classification is based on simplified rules around volatility, drawdown, trend and composite score.

This is not a regulatory MiFID suitability assessment. It is a professional demonstration of client-aware thinking.

### 5. Product Mapping

Instead of generating a generic client pitch, the dashboard maps each asset to a potential product family:

- Capital Protected Note;
- Defensive Autocall;
- Yield Enhancement Note;
- Participation Note;
- Thematic Basket;
- Tracker Certificate;
- Watchlist Only.

This section is particularly relevant for Sales and Structured Products roles because it connects the underlying market view to a possible product angle.

### 6. Executive Briefing

The dashboard generates a Sales desk briefing with:

- top-ranked opportunity;
- best year-to-date performer;
- lowest-volatility asset;
- eligible and restricted assets;
- main risk outlier;
- key market observations.

### 7. Watchlist and Monitoring

The watchlist identifies assets requiring attention because of:

- high volatility;
- material drawdown;
- negative trend;
- weak short-term breadth;
- suitability restrictions.

The dashboard also provides monitoring rules and suggested Sales desk actions.

---

## Project Structure

```text
market_intelligence_sales_workbench_v2/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── src/
    └── __init__.py
```

---

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## Interview Positioning

Suggested explanation:

> I developed a Python and Streamlit market intelligence workbench designed for a Sales desk. The dashboard screens a multi-asset universe, computes performance and risk indicators, ranks opportunities through a transparent composite score, assesses simplified suitability based on client risk profiles, maps underlyings to potential product families and generates a desk briefing for client preparation.

Shorter version:

> This project is a Sales desk preparation tool. It connects market monitoring, risk analytics, opportunity screening, product mapping and client suitability in one professional dashboard.

---

## Why This Project Is Relevant for Sales Roles

The project is relevant because it shows the ability to:

- understand market movements;
- identify client-relevant underlyings;
- compare opportunities across asset classes;
- frame risks clearly;
- think in terms of product suitability;
- automate recurring Sales preparation tasks;
- communicate financial information in a structured way.

---

## Limitations

The project is intentionally transparent about its limitations:

- data is sourced from Yahoo Finance rather than Bloomberg or Refinitiv;
- the scoring model is simplified;
- suitability rules are illustrative only;
- product mapping is rule-based and not a recommendation;
- the dashboard does not provide investment advice.

---

## Possible Improvements

Future improvements could include:

1. Bloomberg or Refinitiv integration.
2. Structured product payoff simulation.
3. Autocall pricing approximation.
4. PDF factsheet generation.
5. CRM-style client database.
6. SQL database for historical signals.
7. Stress testing module.
8. Streamlit Cloud deployment.
9. Authentication layer.
10. Automated daily market briefing.

---

## Disclaimer

This dashboard is a student project for educational and interview demonstration purposes. It does not constitute financial advice, investment research, a portfolio recommendation, financial solicitation or a MiFID suitability assessment.
