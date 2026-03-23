from django.shortcuts import render,redirect
from django.contrib.auth import login
from . models import Food
from . forms import SigninForm, DonationForm,LoginForm


# Create your views here.
def home(request):
    return render(request, 'home.html')
def signin(request):
    if request.method == 'POST':
        form = SigninForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect('login')
    else:
        form =  SigninForm()
        return render(request,'nutrilink/signin.html',{'form':form})  


def login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect('login')
    else:
        form =  LoginForm()
        return render(request,'nutrilink/signin.html',{'form':form})  


def food_listing(request):
    listing = Food.objects.filter(status='available').order_by('pickup-start')
    return render(request, 'nutrilink/listing.html',{'listing':listing})

def donate(request): #let this be recreg.html
    if request.method == 'POST':
        form = DonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.donor = request.user
            donation.save()
            return redirect('donate_success')
    else:
        form =  DonationForm()
        return render(request,'nutrilink/recreg.html',{'form':form})