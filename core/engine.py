from core.api import BinanceAPI

api = BinanceAPI()

def place_order(symbol, side, order_type, qty, price=None):

    payload = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": qty
    }

    if order_type == "LIMIT":
        payload["price"] = price
        payload["timeInForce"] = "GTC"

    result = api.send_request("POST", "/fapi/v1/order", payload)

    return format_output(result)


def format_output(data):
    return {
        "orderId": data.get("orderId"),
        "status": data.get("status"),
        "executedQty": data.get("executedQty"),
        "avgPrice": data.get("avgPrice", "N/A")
    }