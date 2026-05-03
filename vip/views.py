from django.shortcuts import render, redirect, get_object_or_404
from .models import VIPProfile, Service, Booking
from .forms import ServiceForm, BookingForm
from django.contrib.auth.decorators import login_required


@login_required
def vip_dashboard(request):
    vip, created = VIPProfile.objects.get_or_create(user=request.user)

    services_count = Service.objects.filter(vip=vip).count()
    bookings_count = Booking.objects.filter(service__vip=vip).count()

    return render(request, 'vip/dashboard.html', {
        'vip': vip,
        'services_count': services_count,
        'bookings_count': bookings_count
    })
   
@login_required
def add_service(request):
    vip = request.user.vipprofile

    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            service = form.save(commit=False)
            service.vip = vip
            service.save()
            return redirect('vip:services')
    else:
        form = ServiceForm()

    return render(request, 'vip/add_service.html', {'form': form})
    
@login_required
def manage_services(request):
    vip = request.user.vipprofile
    services = Service.objects.filter(vip=vip)

    return render(request, 'vip/services.html', {'services': services})
    
@login_required
def manage_bookings(request):
    vip = request.user.vipprofile
    bookings = Booking.objects.filter(service__vip=vip)

    return render(request, 'vip/manage_bookings.html', {'bookings': bookings})
    
@login_required
def update_booking_status(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    if booking.vip.user != request.user:
        return redirect('vip:dashboard')

    status = request.POST.get('status')

    if status in ['confirmed', 'cancelled']:
        booking.status = status
        booking.save()

    return redirect('vip:manage_bookings')


def vip_list(request):
    vips = VIPProfile.objects.filter(is_verified=True)
    return render(request, 'vip/list.html', {'vips': vips})


def vip_detail(request, vip_id):
    vip = get_object_or_404(VIPProfile, id=vip_id)
    services = vip.services.all()

    return render(request, 'vip/detail.html', {
        'vip': vip,
        'services': services
    })


@login_required
def book_service(request, vip_id):
    vip = get_object_or_404(VIPProfile, id=vip_id)

    if request.method == 'POST':
        form = BookingForm(request.POST)
        form.fields['service'].queryset = vip.services.all()

        if form.is_valid():
            booking = form.save(commit=False)
            booking.customer = request.user
            booking.vip = vip
            booking.save()
            return redirect('vip:my_bookings')
    else:
        form = BookingForm()
        form.fields['service'].queryset = vip.services.all()

    return render(request, 'vip/book.html', {
        'form': form,
        'vip': vip
    })


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(customer=request.user)
    return render(request, 'vip/bookings.html', {'bookings': bookings})
    
    
    
    