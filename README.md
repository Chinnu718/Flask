# Restaurant Menu and Order Calculator

A simple Flask web app that shows a menu and calculates the bill for an order.

## Routes
| Route | Method | Purpose |
|---|---|---|
| `/` | GET | Order form |
| `/menu` | GET | Menu and prices |
| `/about` | GET | About the app |
| `/order` | POST | Validates the input and shows the bill |

## How to run
1. Create a virtual environment: `python -m venv venv`
2. Activate it: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
3. Install Flask: `pip install -r requirements.txt`
4. Start the app: `python app.py`
5. Open http://127.0.0.1:5000

## Validation
The name is required, quantities must be whole numbers from 0 to 20, and at least one item must be ordered.

Author: Chinmaya SD
