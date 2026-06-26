def get_department(case_type):

    mapping = {
        "payment_failed": "payments_ops",
        "wrong_transfer": "dispute_resolution",
        "refund_request": "customer_support",
        "duplicate_payment": "payments_ops",
        "merchant_settlement_delay": "merchant_operations",
        "agent_cash_in_issue": "agent_operations",
        "phishing_or_social_engineering": "fraud_risk",
        "other": "customer_support"
    }

    return mapping[case_type]