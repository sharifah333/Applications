from django.shortcuts import get_object_or_404, render,redirect
from django.http import HttpResponse;
from django.contrib.auth import authenticate, login
from .forms import CustomUserLoginForm
from .forms import UserForm;
from .forms import NewTicketForm;
from django import forms;
from .models import Ticket;
from.filters import TicketFilter;
from django.contrib.auth.decorators import login_required;
import django_filters;
from datetime import date
from django.contrib.auth import logout;


# Create your views here.
def index(request):
    return render(request,"Desk/index.html")

def login_view(request):
    if request.method == 'POST':
        form = CustomUserLoginForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            Role = form.cleaned_data.get('Role')
            user = authenticate(username=username, password=password,Role=Role)
            if user is not None:
                if user.role == 'admin':
                    login(request, user)
                    return redirect('admin')  # or where you want to redirect

                
            else:
                return render(request, 'Desk/login.html', {'form': form, 'error': 'Invalid credentials'})
    else:
        form = CustomUserLoginForm()
    return render(request, 'Desk/login.html', {'form': form})

@login_required
def admin_view(request):
    ticket_count = Ticket.objects.count()
    ticket_open = Ticket.objects.filter(status='open').count()
    ticket_closed =Ticket.objects.filter(status='closed').count()
    ticket_pend =Ticket.objects.filter(status='pending').count()
    ticket_priority =Ticket.objects.filter(priority='high').count()
    today_tickets = Ticket.objects.filter(created_at__date=date.today())
    today_count=today_tickets.count()
    return render(request,"Desk/admin.html",{
        'ticket_count': ticket_count,
        'ticket_open':ticket_open,
        'tickect_closed':ticket_closed,
        'ticket_pend':ticket_pend,
        'ticket_priority':ticket_priority,
        'today_count':today_count
    })

def reg_view(request):
    if request.method == 'POST':
         form = UserForm(data=request.POST)
         if form.is_valid():
                user = form.save(commit=False)
                user.set_password(form.cleaned_data['password'])
                user.save()
                return redirect('admin')
    else:
         form = UserForm()  
    return render(request, 'Desk/RegisterUser.html',{'form':form})
def staff_view(request):
    if request.method == 'POST':
         form = UserForm(data=request.POST)
         if form.is_valid():
                user = form.save(commit=False)
                user.set_password(form.cleaned_data['password'])
                user.save()
                return redirect('admin')
    else:
         form = UserForm()  
    return render(request, 'Desk/RegisterStaff.html',{'form':form})

def Ticket_view(request):
     Tickets = Ticket.objects.all()
     ticket_filter = TicketFilter(request.GET, queryset=Tickets)
     return render(request, 'Desk/Tickets.html',{'filter': ticket_filter,
        'tickets': ticket_filter.qs})

def Logout_view(request):
     logout(request)
     return redirect('index')

def createTicket_view(request):
     ##submitted=False
     if request.method == 'POST':
         form = NewTicketForm(data=request.POST) 
         if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()
             
            return redirect('Ticket')
     else:
         form= NewTicketForm()
     
     return render(request,'Desk/createTicket.html',{'form':form},)

def ticketdetail_veiw(request,pk):
     ticket =get_object_or_404(Ticket,pk=pk)
     return render(request, 'Desk/ticketDetail.html',{'ticket':ticket})
     