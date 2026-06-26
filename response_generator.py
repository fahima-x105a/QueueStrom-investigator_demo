def generate(case_type):

    if case_type == "payment_failed":
        return (
            "Customer reports payment failure.",
            "Verify payment logs.",
            "We are investigating your payment."
        )

    ...