"""
Payment Service (Mock Implementation)

This is a placeholder service for payment processing.
In production, integrate with actual payment gateways like:
- Razorpay (India)
- Stripe (International)
- PayPal
"""

from decimal import Decimal
from typing import Dict
import uuid


class PaymentService:
    """Mock payment service for match bookings."""
    
    @staticmethod
    def create_payment_intent(amount: Decimal, currency: str = 'INR', 
                             metadata: Dict = None) -> Dict:
        """
        Create a payment intent (mock).
        
        Args:
            amount: Amount to charge
            currency: Currency code
            metadata: Additional metadata (match_id, player_id, etc.)
        
        Returns:
            Dict with payment intent details
        """
        payment_id = f"pay_{uuid.uuid4().hex[:16]}"
        
        return {
            'payment_id': payment_id,
            'amount': float(amount),
            'currency': currency,
            'status': 'pending',
            'metadata': metadata or {}
        }
    
    @staticmethod
    def confirm_payment(payment_id: str) -> Dict:
        """
        Confirm a payment (mock - always succeeds).
        
        Args:
            payment_id: Payment ID to confirm
        
        Returns:
            Dict with payment status
        """
        return {
            'payment_id': payment_id,
            'status': 'paid',
            'confirmed_at': 'mock_timestamp'
        }
    
    @staticmethod
    def refund_payment(payment_id: str, amount: Decimal = None) -> Dict:
        """
        Refund a payment (mock).
        
        Args:
            payment_id: Payment ID to refund
            amount: Amount to refund (None for full refund)
        
        Returns:
            Dict with refund status
        """
        refund_id = f"refund_{uuid.uuid4().hex[:16]}"
        
        return {
            'refund_id': refund_id,
            'payment_id': payment_id,
            'amount': float(amount) if amount else None,
            'status': 'refunded'
        }
    
    @staticmethod
    def split_payment(total_amount: Decimal, num_players: int) -> Decimal:
        """
        Calculate per-player cost for split payment.
        
        Args:
            total_amount: Total cost
            num_players: Number of players
        
        Returns:
            Cost per player
        """
        return round(total_amount / num_players, 2)


# Example integration with Razorpay (commented out)
"""
import razorpay

class RazorpayPaymentService:
    def __init__(self, key_id, key_secret):
        self.client = razorpay.Client(auth=(key_id, key_secret))
    
    def create_payment_intent(self, amount, currency='INR', metadata=None):
        order = self.client.order.create({
            'amount': int(amount * 100),  # Amount in paise
            'currency': currency,
            'notes': metadata or {}
        })
        return order
    
    def confirm_payment(self, payment_id):
        payment = self.client.payment.fetch(payment_id)
        return payment
    
    def refund_payment(self, payment_id, amount=None):
        refund = self.client.payment.refund(payment_id, {
            'amount': int(amount * 100) if amount else None
        })
        return refund
"""
