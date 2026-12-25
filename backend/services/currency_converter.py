
import httpx


API_URL = "https://open.er-api.com/v6/latest/INR"


def get_exchange_rates():

    try:
        response = httpx.get(
            API_URL,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        if data.get("result") != "success":
            raise ValueError("Exchange rate API failed")

        return data["rates"]

    except httpx.RequestError as error:
        raise RuntimeError(
            f"Currency API connection failed: {error}"
        )


def convert_currency(amount, target_currency):

    rates = get_exchange_rates()

    target_currency = target_currency.upper()

    if target_currency not in rates:
        raise ValueError("Unsupported currency")

    converted_amount = amount * rates[target_currency]

    return {
        "original_amount": amount,
        "from_currency": "INR",
        "to_currency": target_currency,
        "exchange_rate": rates[target_currency],
        "converted_amount": round(converted_amount, 2)
    }
