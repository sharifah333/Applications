from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from . models import CustomUser
from . models import Ticket
 
class CustomUserLoginForm(AuthenticationForm):
    Role = forms.ChoiceField(
        choices=[
            ('admin', 'Admin'),
            ('user', 'User'),
            ('support','Support')
        ],
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=True
    )
class UserForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ('first_name','last_name','username','email','phone','role','password')
        widgets ={
            'first_name': forms.TextInput(attrs={'class':'form_contol'}),
            'last_name': forms.TextInput(attrs={'class':'form_contol'}),
            'username': forms.TextInput(attrs={'class':'form_contol'}),
            'email': forms.EmailInput(attrs={'class':'form_contol'}),
            'phone': forms.TextInput(attrs={'class':'form_contol'}),
            'password': forms.PasswordInput(attrs={'class':'form_contol'}),
            'role': forms.Select(attrs={'class':'form_contol'}),
        }
class NewTicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields =('subject','description','priority','status','assigned_to',)
    
        widgets ={
            'subject':forms.TextInput(attrs={'class':'form_contol', 'placeholder':'Subject'}),
            'description':forms.Textarea(attrs={'class':'form_contol','placeholder':'Description','rows':4}),
            'priority':forms.RadioSelect(attrs={'class':'form_check_input'}),
            'status':forms.RadioSelect(attrs={'class':'form_check_input'}),
            'assigned_to':forms.Select(attrs={'class':'form_select'}),
            'created_by':forms.TextInput(attrs={'class':'form_contol','placeholder':'Created by'}),

        }
