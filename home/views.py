from .models import Vendor, Customer
from django.shortcuts import render, get_object_or_404
from django.contrib import messages

def show_customers(request):
    vendors = Vendor.objects.all()
    customers = Customer.objects.select_related("vendor").all()
    return render(request, "customers.html", {"vendors": vendors, "customers": customers})


def add_vendor(request):
    if request.method == "POST":
        vname = request.POST.get("vname").strip()
        company = request.POST.get("company", "").strip()

        if Vendor.objects.filter(name__iexact=vname).exists():
            messages.error(request, "Vendor with this name already exists.")
        else:
            Vendor.objects.create(name=vname, company=company)
            messages.success(request, "Vendor added successfully.")

    return show_customers(request)


def add_customer(request):
    if request.method == "POST":
        cname = request.POST.get("cname").strip()
        cemail = request.POST.get("cemail").strip()
        vendor_id = request.POST.get("vendor")

        if Customer.objects.filter(name__iexact=cname).exists():
            messages.error(request, "Customer with this name already exists.")
        elif cemail and Customer.objects.filter(email__iexact=cemail).exists():
            messages.error(request, "Customer with this email already exists.")
        else:
            vendor = get_object_or_404(Vendor, id=vendor_id)
            Customer.objects.create(name=cname, email=cemail, vendor=vendor)
            messages.success(request, "Customer added successfully.")

    return show_customers(request)


def update_customer(request):
    if request.method == "POST":
        cid = request.POST.get("cid")
        cname = request.POST.get("cname").strip()
        cemail = request.POST.get("cemail").strip()
        vendor_id = request.POST.get("vendor")

        customer = get_object_or_404(Customer, id=cid)

        # Check for duplicate name/email excluding current customer
        if Customer.objects.filter(name__iexact=cname).exclude(id=cid).exists():
            messages.error(request, "Another customer with this name already exists.")
        elif cemail and Customer.objects.filter(email__iexact=cemail).exclude(id=cid).exists():
            messages.error(request, "Another customer with this email already exists.")
        else:
            customer.name = cname
            customer.email = cemail
            customer.vendor = get_object_or_404(Vendor, id=vendor_id)
            customer.save()
            messages.success(request, "Customer updated successfully.")

    return show_customers(request)


def delete_customer(request):
    if request.method == "POST":
        cid = request.POST.get("cid")
        customer = get_object_or_404(Customer, id=cid)
        customer.delete()
        messages.success(request, "Customer deleted successfully.")
    return show_customers(request)
