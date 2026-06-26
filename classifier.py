def classify(text: str) -> str:
    text = text.lower()

    # Payment Failed
    if any(keyword in text for keyword in [
        "payment failed",
        "deducted",
        "debited",
        "transaction failed",
        "money deducted"
    ]):
        return "payment_failed"

    # Refund Request
    elif any(keyword in text for keyword in [
        "refund",
        "money back",
        "return payment"
    ]):
        return "refund_request"

    # Wrong Transfer
    elif any(keyword in text for keyword in [
        "wrong transfer",
        "wrong person",
        "sent money to the wrong person",
        "sent to wrong",
        "mistaken transfer"
    ]):
        return "wrong_transfer"

    # Duplicate Payment
    elif any(keyword in text for keyword in [
        "duplicate",
        "charged twice",
        "paid twice",
        "double payment",
        "charged double"
    ]):
        return "duplicate_payment"

    # Merchant Settlement Delay
    elif any(keyword in text for keyword in [
        "merchant settlement",
        "settlement delayed",
        "settlement delay",
        "merchant payment delayed"
    ]):
        return "merchant_settlement_delay"

    # Agent Cash In Issue
    elif any(keyword in text for keyword in [
        "cash in",
        "cash-in",
        "cashin",
        "agent issue",
        "agent cash in"
    ]):
        return "agent_cash_in_issue"

    # Phishing / Social Engineering
    elif any(keyword in text for keyword in [
        "phishing",
        "otp",
        "scam",
        "fraud",
        "social engineering"
    ]):
        return "phishing_or_social_engineering"

    # Default
    return "other"