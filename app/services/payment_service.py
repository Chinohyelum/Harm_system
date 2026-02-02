from datetime import datetime


class PaymentService:
    """
    Handles payment verification.
    This service DOES NOT process payments.
    It only verifies payment status from an external system.
    """

    # BYPASS FLAG (VERY IMPORTANT)
    EXTERNAL_PAYMENT_ENABLED = False

    @staticmethod
    def verify_ict_fee(student):
        """
        Verify ICT fee payment.
        """
        if not PaymentService.EXTERNAL_PAYMENT_ENABLED:
            # BYPASS MODE (development/testing)
            return True

        # 🔌 External payment system call (placeholder)
        return PaymentService._external_verify(
            student.registration_number, "ICT"
        )

    @staticmethod
    def verify_tuition_fee(student):
        """
        Verify tuition fee payment.
        """
        if not PaymentService.EXTERNAL_PAYMENT_ENABLED:
            return True

        return PaymentService._external_verify(
            student.registration_number, "TUITION"
        )

    @staticmethod
    def can_book(student):
        """
        Final decision: can student book a bunk?
        """
        ict_paid = PaymentService.verify_ict_fee(student)
        tuition_paid = PaymentService.verify_tuition_fee(student)

        return ict_paid and tuition_paid

    @staticmethod
    def _external_verify(reg_no, fee_type):
        """
        Simulates a call to an external payment system.
        Replace this when API is available.
        """
        # Example:
        # response = requests.get("https://payment-api/verify", ...)
        # return response.json()["paid"]

        raise NotImplementedError(
            "External payment system not yet integrated"
        )
