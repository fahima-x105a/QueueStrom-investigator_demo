from matcher import find_relevant_transaction
from classifier import classify
from schemas import TicketRequest, TicketResponse


def analyze_ticket(ticket: TicketRequest) -> TicketResponse:

    # Find relevant transaction
    matched_tx = find_relevant_transaction(ticket.transaction_history)

    if matched_tx:
        relevant_transaction = matched_tx.transaction_id
        evidence = "consistent"
    else:
        relevant_transaction = None
        evidence = "insufficient_data"

    # Classify complaint
    case_type = classify(ticket.complaint)

    # Payment Failed
    if case_type == "payment_failed":
        return TicketResponse(
            ticket_id=ticket.ticket_id,
            relevant_transaction_id=relevant_transaction,
            evidence_verdict=evidence,
            case_type="payment_failed",
            severity="medium",
            department="payments_ops",
            agent_summary="Customer reports money deducted but payment failed.",
            recommended_next_action="Verify payment logs and reverse debit if necessary.",
            customer_reply="We are checking your failed payment. Please wait while we investigate.",
            human_review_required=False,
            confidence=0.90 if matched_tx else 0.60,
            reason_codes=["payment_failed_detected"]
        )

    # Refund Request
    elif case_type == "refund_request":
        return TicketResponse(
            ticket_id=ticket.ticket_id,
            relevant_transaction_id=relevant_transaction,
            evidence_verdict=evidence,
            case_type="refund_request",
            severity="medium",
            department="dispute_resolution",
            agent_summary="Customer requested a refund.",
            recommended_next_action="Verify refund eligibility and process refund.",
            customer_reply="Your refund request has been received and is under review.",
            human_review_required=False,
            confidence=0.85,
            reason_codes=["refund_requested"]
        )

    # Wrong Transfer
    elif case_type == "wrong_transfer":
        return TicketResponse(
            ticket_id=ticket.ticket_id,
            relevant_transaction_id=relevant_transaction,
            evidence_verdict=evidence,
            case_type="wrong_transfer",
            severity="high",
            department="dispute_resolution",
            agent_summary="Customer transferred money to the wrong recipient.",
            recommended_next_action="Investigate transfer and attempt recovery if possible.",
            customer_reply="We are reviewing your transfer request.",
            human_review_required=True,
            confidence=0.88,
            reason_codes=["wrong_transfer_detected"]
        )

    # Duplicate Payment
    elif case_type == "duplicate_payment":
        return TicketResponse(
            ticket_id=ticket.ticket_id,
            relevant_transaction_id=relevant_transaction,
            evidence_verdict=evidence,
            case_type="duplicate_payment",
            severity="medium",
            department="payments_ops",
            agent_summary="Customer reports duplicate payment.",
            recommended_next_action="Check duplicate transactions and initiate reversal if confirmed.",
            customer_reply="We are investigating the duplicate payment.",
            human_review_required=False,
            confidence=0.87,
            reason_codes=["duplicate_payment_detected"]
        )

    # Merchant Settlement Delay
    elif case_type == "merchant_settlement_delay":
        return TicketResponse(
            ticket_id=ticket.ticket_id,
            relevant_transaction_id=relevant_transaction,
            evidence_verdict=evidence,
            case_type="merchant_settlement_delay",
            severity="medium",
            department="merchant_operations",
            agent_summary="Merchant settlement appears delayed.",
            recommended_next_action="Verify settlement status and notify merchant.",
            customer_reply="We are checking the settlement status.",
            human_review_required=False,
            confidence=0.86,
            reason_codes=["merchant_settlement_delay"]
        )

    # Agent Cash In Issue
    elif case_type == "agent_cash_in_issue":
        return TicketResponse(
            ticket_id=ticket.ticket_id,
            relevant_transaction_id=relevant_transaction,
            evidence_verdict=evidence,
            case_type="agent_cash_in_issue",
            severity="high",
            department="agent_operations",
            agent_summary="Customer reported an agent cash-in issue.",
            recommended_next_action="Verify cash-in logs with the agent.",
            customer_reply="We are reviewing your cash-in issue.",
            human_review_required=True,
            confidence=0.85,
            reason_codes=["cash_in_issue"]
        )

    # Phishing / Fraud
    elif case_type == "phishing_or_social_engineering":
        return TicketResponse(
            ticket_id=ticket.ticket_id,
            relevant_transaction_id=relevant_transaction,
            evidence_verdict=evidence,
            case_type="phishing_or_social_engineering",
            severity="critical",
            department="fraud_risk",
            agent_summary="Possible phishing or social engineering attempt.",
            recommended_next_action="Escalate to fraud team immediately.",
            customer_reply="Please do not share your OTP or PIN. Our fraud team is reviewing your report.",
            human_review_required=True,
            confidence=0.95,
            reason_codes=["phishing_detected"]
        )

    # Default
    return TicketResponse(
        ticket_id=ticket.ticket_id,
        relevant_transaction_id=relevant_transaction,
        evidence_verdict=evidence,
        case_type="other",
        severity="low",
        department="customer_support",
        agent_summary="Complaint received.",
        recommended_next_action="Manual review required.",
        customer_reply="Thank you for contacting us. We are reviewing your complaint.",
        human_review_required=False,
        confidence=0.50,
        reason_codes=["initial_analysis"]
    )