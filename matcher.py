from schemas import Transaction


def find_relevant_transaction(transactions):

    if not transactions:
        return None

    for tx in transactions:
        if tx.status == "failed":
            return tx

    return transactions[-1]