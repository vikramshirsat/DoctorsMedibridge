from django.shortcuts import render, redirect, get_object_or_404
from datetime import datetime
from .models import Bill, BillItem
from .forms import BillForm, BillItemFormSet
from django.core.paginator import Paginator  
from django.db.models import Q
from decimal import Decimal
import razorpay
from django.conf import settings
from django.http import JsonResponse
from django.contrib.auth import logout

# Home page
def home(request):
    return render(request, 'billing/home.html')

# Create Bill
def create_bill(request):

    # Get last bill for auto increment
    last_bill = Bill.objects.order_by('-id').first()

    # -------- AUTO INVOICE NUMBER --------
    if last_bill and last_bill.invoice_no:
        last_invoice = int(last_bill.invoice_no)
        next_invoice_no = f"{last_invoice + 1:03d}"
    else:
        next_invoice_no = "001"

    # -------- AUTO PATIENT ID --------
    if last_bill and last_bill.patient_id:
        last_patient = int(last_bill.patient_id.replace('P', ''))
        next_patient_id = f"P{last_patient + 1:03d}"
    else:
        next_patient_id = "P001"


    if request.method == 'POST':

        form = BillForm(request.POST)
        formset = BillItemFormSet(request.POST)

        if form.is_valid() and formset.is_valid():

            bill = form.save(commit=False)

            # Assign auto generated values
            bill.invoice_no = next_invoice_no
            bill.patient_id = next_patient_id
            bill.invoice_date = datetime.now().date()
            bill.payment_status = "Pending"

            bill.save()

            # Attach formset to bill
            formset.instance = bill
            items = formset.save(commit=False)

            total = 0

            for item in items:
                item.subtotal = item.quantity * item.price
                item.save()
                total += item.subtotal

            bill.total_amount = total
            bill.save()

            return redirect('bill_summary', id=bill.id)

        else:
            print("FORM ERRORS:", form.errors)
            print("FORMSET ERRORS:", formset.errors)

    else:
        form = BillForm()
        formset = BillItemFormSet()


    return render(request, 'billing/create_bill.html', {
        "form": form,
        "formset": formset,
        "next_patient_id": next_patient_id,
        "next_invoice_no": next_invoice_no
    })
    
# Update Bill
def update_bill(request, id):
    bill = get_object_or_404(Bill, id=id)

    if request.method == 'POST':
        form = BillForm(request.POST, instance=bill)
        formset = BillItemFormSet(request.POST, instance=bill)

        if form.is_valid() and formset.is_valid():
            bill = form.save()

            items = formset.save(commit=False)

            for item in items:
                item.bill = bill
                item.subtotal = item.quantity * item.price
                item.save()

            for obj in formset.deleted_objects:
                obj.delete()

            # 🔥 Recalculate total properly
            total = 0
            for item in bill.items.all():
                item.subtotal = item.quantity * item.price
                item.save()
                total += item.subtotal

            bill.total_amount = total
            bill.save()

            return redirect('bill_summary', id=bill.id)

    else:
        form = BillForm(instance=bill)
        formset = BillItemFormSet(instance=bill)

    return render(request, 'billing/create_bill.html', {
        'form': form,
        'formset': formset
    })
    
# Bill Summary
def bill_summary(request, id):
    bill = Bill.objects.get(id=id)
    items = bill.items.all()

    subtotal = sum(item.subtotal for item in items)

    gst = subtotal * Decimal('0.05')
    grand_total = subtotal + gst

    context = {
        "bill": bill,
        "items": items,
        "subtotal": subtotal,
        "gst": gst,
        "grand_total": grand_total,
    }

    return render(request, "billing/bill_summary.html", context)

# List all bills with pagination and search
def view_all_bills(request):
    query = request.GET.get('q')
    bills = Bill.objects.all().order_by('-id')

    if query:
        bills = bills.filter(
            Q(patient_name__icontains=query) |
            Q(invoice_no__icontains=query)
        )

    paginator = Paginator(bills, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Pass subtotal, gst, grand_total for each bill dynamically
    for bill in page_obj:
        bill.subtotal_amount = bill.subtotal()
        bill.gst_amount = bill.gst()
        bill.grand_total_amount = bill.grand_total()

    return render(request, 'billing/view_all_bills.html', {
        'page_obj': page_obj
    })

# Delete a bill
def delete_bill(request, id):
    bill = get_object_or_404(Bill, id=id)
    if request.method == 'POST':
        bill.delete()
    return redirect('view_all_bills')

def create_payment(request, id):
    bill = get_object_or_404(Bill, id=id)

    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    # Recalculate total properly
    subtotal = sum(item.subtotal for item in bill.items.all())
    gst = subtotal * Decimal('0.05')
    grand_total = subtotal + gst

    amount = int(grand_total * 100)

    order = client.order.create({
        "amount": amount,
        "currency": "INR",
        "payment_capture": 1
    })

    bill.razorpay_order_id = order['id']
    bill.save()

    return JsonResponse({
        "order_id": order["id"],
        "amount": order["amount"],
        "key": settings.RAZORPAY_KEY_ID
    })

def payment_success(request, id):
    bill = get_object_or_404(Bill, id=id)

    payment_id = request.GET.get("payment_id")

    bill.razorpay_payment_id = payment_id
    bill.payment_status = "Paid"
    bill.save()

    return redirect("view_all_bills")

def mark_cash_payment(request, id):
    bill = get_object_or_404(Bill, id=id)
    
    if request.method == "POST":
        bill.payment_status = "Paid"
        bill.payment_method = "Cash"
        bill.save()

    return redirect("bill_summary", id=bill.id)

def logout(request):
    logout(request)
    return redirect('login')
