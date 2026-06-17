# Bitcoin Price Monitor for Odoo 18

A complete Bitcoin monitoring application for **Odoo 18 Community**.

The application retrieves the latest Bitcoin price from the CoinGecko API through a FastAPI service, stores historical prices in Odoo, automatically updates data using a Cron job, and displays a modern dashboard built with **OWL** and **Chart.js**.

---

## Features

* 📈 Real-time Bitcoin price monitoring
* 🔄 Automatic updates with Odoo Cron
* 🚀 FastAPI REST integration
* 🌍 CoinGecko public API
* 📊 Interactive dashboard built with OWL
* 📉 Historical price visualization with Chart.js
* ⚠️ Configurable price alerts
* 💾 PostgreSQL data persistence
* ⚙️ Settings page
* 📋 Historical price records
* 🎯 Automatic initialization on first installation

---

## Technologies

* Odoo 18 Community
* Python
* FastAPI
* OWL Framework
* JavaScript
* XML
* PostgreSQL
* Docker
* Chart.js
* REST API
* CoinGecko API

---

# Screenshots

## Dashboard

![Dashboard](screenshots/dashboard.png)

---

## Settings

![Settings](screenshots/settings.png)

---

## Price History

![History](screenshots/history.png)

---

## Odoo Graph View

![Graph](screenshots/graph.png)

---

## Architecture

```
           CoinGecko API
                  │
                  ▼
             FastAPI Service
                  │
             REST API (JSON)
                  │
                  ▼
               Odoo 18
                  │
      ┌───────────┴───────────┐
      │                       │
 Dashboard (OWL)        PostgreSQL
   + Chart.js          Historical Data
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/domadordelvent/odoo-bitcoin-price-monitor.git
```

Start the Docker environment:

```bash
docker compose up -d
```

Install the **Bitcoin Price Monitor** module from the Odoo Apps menu.

During installation the module automatically:

* Creates the default Bitcoin Monitor
* Retrieves the first real Bitcoin price
* Starts the scheduled Cron updates

---

## Video Demonstration

https://youtu.be/bbklz8pzk5w 

---

## Highlights

* Odoo ORM
* OWL Dashboard
* Chart.js Integration
* FastAPI REST API
* CoinGecko Integration
* Scheduled Cron Jobs
* Historical Price Tracking
* Configurable Alerts
* PostgreSQL Persistence
* Docker Environment
* Post-install Hook Initialization

---

## Repository Structure

```
bitcoin_price_monitor/
│
├── data/
├── models/
├── security/
├── static/
│   ├── description/
│   │   └── icon.png
│   └── src/
│       ├── js/
│       └── xml/
├── views/
├── hooks.py
├── __init__.py
├── __manifest__.py
└── README.md
```

---

## Author

**Jordi Prim**

GitHub
https://github.com/domadordelvent

YouTube
https://www.youtube.com/@jordiprim2668
