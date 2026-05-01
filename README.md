# TradeCLI Pro 🚀

A lightweight and modular **Python CLI trading bot** for placing orders on **Binance Futures Testnet (USDT-M)**.

This project was developed as part of the **Primetrade.ai Python Developer Internship Assignment**.

---

## 📌 Features

* ✅ Place **MARKET** and **LIMIT** orders
* ✅ Supports both **BUY** and **SELL** sides
* ✅ CLI-based input using `argparse`
* ✅ Clean modular architecture
* ✅ Logging of API responses and errors
* ✅ Input validation with meaningful error messages
* ✅ Uses Binance Futures **Testnet (safe environment)**

---

## 🗂️ Project Structure

```
tradecli-pro/
│
├── core/
│   ├── broker.py        # Binance client setup
│   ├── executor.py      # Order execution logic
│   ├── validator.py     # Input validation
│   └── logger.py        # Logging configuration
│
├── logs/                # Sample execution logs
│   ├── market_order.log
│   └── limit_order.log
│
├── main.py              # CLI entry point
├── requirements.txt
├── .env.example         # API key template
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```
git clone https://github.com/Rishi-rsk/tradecli-pro.git
cd tradecli-pro
```

---

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

### 3. Setup Binance Testnet API

1. Go to: https://testnet.binancefuture.com
2. Create a Testnet account
3. Generate API Key & Secret
4. Enable **Futures Trading permission**

---

### 4. Configure environment variables

Create a `.env` file:

```
API_KEY=your_api_key_here
API_SECRET=your_api_secret_here
```

---

## ▶️ How to Run

### 🔹 Market Order

```
python main.py --symbol BTCUSDT --side SELL --type MARKET --qty 0.001
```

---

### 🔹 Limit Order

```
python main.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 60000
```

---

## 📊 Sample Output

```
ORDER REQUEST
{'symbol': 'BTCUSDT', 'side': 'SELL', 'type': 'MARKET', 'qty': 0.001}

SUCCESS
{
  'orderId': 13097057731,
  'status': 'NEW',
  'executedQty': '0.0000',
  'avgPrice': '0.00'
}
```

---

## 🧾 Logging

* Logs are stored in `logs/` directory
* Includes:

  * API request details
  * API responses
  * Errors and exceptions

---

## ⚠️ Notes

* This project uses **Binance Futures Testnet**, not real trading
* Orders may remain in **NEW** state due to **low testnet liquidity**
* BUY orders require sufficient testnet balance (USDT)

---

## 🧠 Design Decisions

* Modular architecture for scalability
* Separation of concerns:

  * API handling
  * Business logic
  * Validation
  * CLI interface
* Environment variables used for secure API key management

---

## 📦 Requirements

```
python-binance
python-dotenv
```

---

## 👨‍💻 Author

**Rishi Kulshresth**
B.Tech CSE (AI), Shoolini University

---

## 📌 Submission Note

This project fulfills all core requirements:

* ✔ Order placement (Market & Limit)
* ✔ CLI input handling
* ✔ Logging & error handling
* ✔ Clean and modular code structure

---

⭐ *Thank you for reviewing my assignment!*
