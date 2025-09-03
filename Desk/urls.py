from django.urls import path
from . import views
urlpatterns = [
    path("index",views.index, name='index'),
    path("login",views.login_view,name='login'),
    path("admin",views.admin_view,name='admin'),
    path("RegisterUser",views.reg_view,name='reg'),
    path("RegisterStaff",views.staff_view,name='staff'),
    path("Tickets",views.Ticket_view,name='Ticket'),
    path("logout",views.Logout_view,name='logout'),
    path("createTicket",views.createTicket_view,name='createTicket'),
    path("ticket/<int:pk>/",views.ticketdetail_veiw,name='details')
]