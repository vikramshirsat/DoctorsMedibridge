from django.db import models
from decimal import Decimal

# Create your models here.
class Bill(models.Model):
    invoice_no = models.CharField(max_length=20, blank=True)
    invoice_date = models.DateField(blank=True, null=True)
    patient_id = models.CharField(max_length=20, unique=True, blank=True)
    patient_name = models.CharField(max_length=100)
    patient_mobile_no = models.CharField(max_length=15)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2,blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(
        max_length=20,
        choices=[("Pending", "Pending"), ("Paid", "Paid")],
        default="Pending"
)
    payment_method = models.CharField(max_length=20, blank=True, null=True)
    razorpay_order_id = models.CharField(max_length=100, blank=True, null=True)
    razorpay_payment_id = models.CharField(max_length=100, blank=True, null=True)
    
    def __str__(self):
        return self.invoice_no

# ====== Calculate subtotal dynamically ======
    def subtotal(self):
        total = sum(item.subtotal for item in self.items.all())
        return total

    # ====== Calculate GST 5% ======
    def gst(self):
        return self.subtotal() * Decimal('0.05')

    # ====== Calculate grand total (subtotal + GST) ======
    def grand_total(self):
        return self.subtotal() + self.gst()

    
class BillItem(models.Model):
    bill = models.ForeignKey(
        Bill,
        related_name='items',
        on_delete=models.CASCADE
    )

    medicine_name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    timing = models.CharField(max_length=100)

    def timing_list(self):
        return self.timing.split(',') # returns list ['Morning', 'Night']

    def __str__(self):
        return self.medicine_name