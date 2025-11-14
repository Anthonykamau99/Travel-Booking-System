from django.shortcuts import render, redirect
from .models import Payment
import uuid

def make_payment(request):
    
    if request.method == 'POST':
        amount = request.POST.get('amount')

        
        user_id = 1  
        
        
        reference = str(uuid.uuid4()).replace('-', '')[:12]
        
        
        payment = Payment.objects.create(
    
    amount=amount,
    reference=reference,
    status='SUCCESS' 
        )

        
        return redirect('payment-success', reference=payment.reference)

    
    return render(request, 'payments/make_payment.html')


def payment_success(request, reference):
    
    payment = Payment.objects.get(reference=reference)
    return render(request, 'payments/payment_success.html', {'reference': payment.reference})


def payment_failed(request):
    
    return render(request, 'payments/payment_failed.html')



