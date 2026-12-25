
from services.currency_converter import convert_currency

try:

    result = convert_currency(2800, "USD")

    print("\nCURRENCY CONVERSION SUCCESSFUL")

    print("Original Amount:", result["original_amount"], "INR")

    print("Exchange Rate:", result["exchange_rate"])

    print("Converted Amount:", result["converted_amount"], "USD")

except Exception as error:

    print("Error:", error)
