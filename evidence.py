def check_evidence(case_type, tx):

    if tx is None:
        return "insufficient_data"

    if case_type == "payment_failed" and tx.status == "failed":
        return "consistent"

    return "inconsistent"