# Binance Futures Testnet Trading Bot

## Overview

A simple Python command-line trading bot that places Market and Limit orders on Binance Futures Testnet (USDT-M).

## Features

* Place MARKET orders
* Place LIMIT orders
* BUY and SELL support
* Command-line interace using argparse
* Input validation
* Logging of requests, responses, and errors
* Exception handling

## Project Structure

trading_bot/

├── bot/

│   ├── client.py

│   ├── orders.py

│   ├── validators.py

│   └── logging_config.py

├── logs/

├── cli.py

├── requirements.txt

├── .env.example

└── README.md

## Setup

### Clone the Repository

git clone 

cd trading_bot

### Create Virtual Environment

python -m venv venv

### Activate Virtual Environment

Windows:

venv\Scripts\activate

### Install Dependencies

pip install -r requirements.txt

### Configure Environment Variables

Create a .env file:

API_KEY=your_api_key

API_SECRET=your_api_secret

## Usage

### Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order

python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000

## Assumptions

* User has a Binance Futures Testnet account.
* Valid API credentials are configured.
* Trading symbol exists on Binance Futures Testnet.

## Logging

Logs are stored in:

logs/trading.log
