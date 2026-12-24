# Dokme: Telegram Mini App Stationery Shop

A demo stationery shop with prices in Toman, built from my Telegram Mini App shop template: FastAPI, aiogram 3, PostgreSQL and vanilla JavaScript.

## Features

- Catalog with search, category filters and a cart that is saved on the device
- Server-side price calculation and verification of Telegram's signed user data
- Payment by card transfer, with the receipt sent to the bot as a photo
- Admin panel inside Telegram for products, photos, orders, FAQ and contact info
- `/myorders` for customers and `/cancel` for the admin

## Demo data

`backend/seed_data.py` holds 10 products in three categories, with images in `backend/seed_images/`. After setting up `.env`:

```bash
cd backend
python seed.py            # only if there are no products
python seed.py --reset    # deletes all products first
```

The card details in `frontend/index.html` are placeholders, so don't send real money.

## Run it

You need Python 3.11+, a PostgreSQL database, a bot token from [@BotFather](https://t.me/BotFather) and your numeric Telegram ID (from [@userinfobot](https://t.me/userinfobot)).

```bash
cp .env.example .env          # then fill it in
cd backend
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Tables are created on startup. Serve `frontend/` from any static host.

Telegram needs a public HTTPS address for the webhook, so for local testing use a tunnel such as [ngrok](https://ngrok.com). The shop only places orders when opened from the bot.

## Environment variables

| Variable | Value |
|---|---|
| `BOT_TOKEN` | Token from BotFather |
| `ADMIN_ID` | Telegram ID of the shop owner |
| `WEBHOOK_URL` | Backend address ending in `/webhook` |
| `WEBHOOK_SECRET` | Random string |
| `DATABASE_URL` | PostgreSQL connection string |
| `ADMIN_API_TOKEN` | Random string for the `X-Admin-Token` header |
| `SHOP_NAME` | Name shown by the bot |
| `SHOP_FRONTEND_URL` | Frontend address; also the only origin CORS allows |

## Deploy

- **Backend:** set the root directory to `backend`, build with `pip install -r requirements.txt` and start with `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
- **Frontend:** publish `frontend/` as a static site. There is no build step.
- **Database:** any managed PostgreSQL.

## API

| Method and path | Access |
|---|---|
| `GET /products`, `GET /products/{id}/photo` | Public |
| `POST /orders/` | Signed Telegram `init_data` |
| `POST /products/`, `PATCH /products/{id}` | Admin token |
| `GET /orders`, `PATCH /orders/{id}` | Admin token |

An order sends `init_data`, the delivery details and `items: [{"id": 1, "quantity": 2}]`.

## Order statuses

| New status | Allowed from |
|---|---|
| `pending_confirmation` | `pending_payment`, `rejected` |
| `confirmed` | `pending_payment`, `pending_confirmation`, `rejected` |
| `rejected` | `pending_payment`, `pending_confirmation` |
| `delivered` | `confirmed` |

## Tests

```bash
pip install pytest httpx
pytest backend/tests
```

Run this from the project root. The tests cover order creation and request checks, using a stand-in database.

## Limitations

- No stock tracking.
- English interface only.
- No database connection pooling.
- Admin edits in progress are lost when the backend restarts.
