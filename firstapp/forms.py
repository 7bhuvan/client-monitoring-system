from django import forms
from .models import Client,Branch,Payment,Call,Login,User
from datetime import date
import datetime
from django.core.exceptions import ValidationError

#class Client form
class ClientForm(forms.ModelForm):
    status_values=[
        ("Active","Active"),
        ("Inactive","Inactive"),
    ]  
    clientname=forms.CharField(label="Clientname",required=False)
    domain=forms.CharField(label="Domain",required=False)
    hasbranch=forms.BooleanField(label="HasBranch",required=False)
    login=forms.CharField(label="Login",required=False)
    password=forms.CharField(label="Password",widget=forms.PasswordInput(render_value=True),required=False)
    contactname=forms.CharField(label="Contactname",required=False)
    mobilenum=forms.CharField(label="Mobilenum",required=False) 
    address=forms.CharField(label="Address",widget=forms.Textarea(attrs={'rows':4,'cols':20}),required=False)
    status=forms.ChoiceField(label="Status",choices=status_values,widget=forms.RadioSelect,required=False)

    class Meta:
        model=Client
        fields="__all__" 



class ClientSearchForm(forms.Form):
    CLIENT_CHOICES = [("", "All")] + list(
        Client.objects.values_list("clientname", "clientname")
    )

    clientname = forms.ChoiceField(
        required=False,
        label="Clientname:",
        choices=CLIENT_CHOICES
    )

    status = forms.ChoiceField(
        choices=[
            ('', 'All'),
            ('Active', 'Active'),
            ('Inactive', 'Inactive'),
        ],
        widget=forms.RadioSelect,
        required=False,
        label="Status:"
    )

    hasbranch = forms.ChoiceField(
        choices=[
            ("", "All"),
            ("True", "Yes"),
            ("False", "No"),
        ],
        required=False,
        label="Has Branch:"
    )





class clienteditform(forms.ModelForm):
    status_values=[
        ("Active","Active"),
        ("Inactive","Inactive"),
    ]
    clientname=forms.CharField(label="Clientname")
    domain=forms.CharField(label="Domain",required=False)
    hasbranch=forms.BooleanField(label="HasBranch",required=False)
    login=forms.CharField(label="Login",required=False)
    password=forms.CharField(label="Password",widget=forms.PasswordInput(render_value=True),required=False)
    contactname=forms.CharField(label="Contactname",required=False)
    mobilenum=forms.CharField(label="Mobilenum",required=False)
    address=forms.CharField(label="Address",widget=forms.Textarea(attrs={'rows':4,'cols':20}),required=False)
    status=forms.ChoiceField(label="Status",choices=status_values,widget=forms.RadioSelect,required=True)

    hidden_clientname=forms.CharField(label="Clientname:",
                                      required=False,
                                      widget=forms.HiddenInput()
                                   )
    hidden_status=forms.CharField(label="Status:",
                             required=False,
                               widget=forms.HiddenInput()
                             )
    hidden_hasbranch=forms.CharField(label="Has Branch:",
                             required=False,
                               widget=forms.HiddenInput()
                             )
    class Meta:
        model=Client
        fields="__all__"

#Class Branch form
class BranchForm(forms.ModelForm):
    status_values=[
        ("Active","Active"),
        ("Inactive","Inactive"),      
    ]
    branchname=forms.CharField(label="Branchname:",required=False)
    
    login=forms.CharField(label="Login:",required=False)
    password=forms.CharField(label="Password",widget=forms.PasswordInput(render_value=True),required=False)
    status=forms.ChoiceField(label="Status:",choices=status_values,widget=forms.RadioSelect,required=False)
    contactname=forms.CharField(label="Contactname",required=False)
    mobilenum=forms.CharField(label="Mobile",required=False)
    address=forms.CharField(label="Address:",widget=forms.Textarea(attrs={"rows":4,"cols":20}),required=False)
    
    class Meta:
        model=Branch
        fields="__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'clientname' in self.fields:
            self.fields['clientname'].label_from_instance = \
                lambda obj: f"{obj.clientname}"
            

class branchSearchForm(forms.Form):
    
    CLIENT_CHOICES = [("","All")] + list(Client.objects.values_list("clientname", "clientname"))
    BRANCH_CHOICES = [("","All")] + list(Branch.objects.values_list("branchname", "branchname"))
    status_choices=[
            ('', 'All'),
            ('Active', 'Active'),
            ('Inactive', 'Inactive'),
        ]

    
    status = forms.ChoiceField(choices=status_choices,required=False,widget=forms.RadioSelect,label="Status:")
    branchname = forms.ChoiceField(required=False,label="Branchname:",choices=BRANCH_CHOICES)
    clientname = forms.ChoiceField(required=False,label="Clientname:",choices=CLIENT_CHOICES)



class brancheditform(forms.ModelForm):
    status_values=[
        ("Active","Active"),
        ("Inactive","Inactive"), 
     ]
    branchname=forms.CharField(label="Branchname:",required=False)
    login=forms.CharField(label="Login:",required=False)
    password=forms.CharField(label="Password",widget=forms.PasswordInput(render_value=True),required=False)
    status=forms.ChoiceField(label="Status:",choices=status_values,widget=forms.RadioSelect,required=False)
    contactname=forms.CharField(label="Contactname",required=False)
    mobilenum=forms.CharField(label="Mobile",required=False)
    address=forms.CharField(label="Address:",widget=forms.Textarea(attrs={"rows":4,"cols":20}),required=False)
    
    hidden_branchname=forms.CharField(label="Branchname:",
                                      required=False,
                                      widget=forms.HiddenInput()
                                   )
    hidden_clientname=forms.CharField(label="Clientname:",
                             required=False,
                             widget=forms.HiddenInput()
                             )
    hidden_status=forms.CharField(label="Status:",
                             required=False,
                             widget=forms.HiddenInput()
                             )
    class Meta:
        model=Branch
        fields="__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if 'clientname' in self.fields:
            self.fields['clientname'].label_from_instance = \
                lambda obj: f"{obj.clientname}"
            self.fields['clientname'].required = False

#Payment Form
class PaymentForm(forms.ModelForm):
    ptype_values=[ 
        ("Cash","Cash"),
        ("Online","Online"),
    ]  
    academicyearid=forms.IntegerField(label="Academicyearid",required=False)
    amount=forms.IntegerField(label="Amount",required=False)
    paidon=forms.DateField(label="paidon",
                           widget=forms.DateInput(attrs={'type': 'date'}),
                           initial=datetime.date.today,required=False)
    paidtype=forms.ChoiceField(label="Paidtype",choices=ptype_values,widget=forms.RadioSelect,required=False)
    paidby=forms.CharField(label="Paidby",required=False)
    recievedby=forms.CharField(label="Recievedby",required=False)
    comments=forms.CharField(label="Comments",widget=forms.Textarea(attrs={'rows':4,'cols':20}),required=False)

    def clean_paidon(self):
       data = self.cleaned_data.get('paidon')
       today = date.today()
       if data and data > today:
        raise forms.ValidationError("Enter a date less than the current date")
       return data

    class Meta: 
        model=Payment
        fields='__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
 
        if 'clientname' in self.fields:
            self.fields['clientname'].label_from_instance = \
                lambda obj: f"{obj.clientname}"
           

        # branch foreign key dropdown (only if present in model)
        if 'branchname' in self.fields:
            self.fields['branchname'].label_from_instance = \
                lambda obj: f"{obj.branchname}"
            

class paymentSearchForm(forms.Form):


    ptype_values=[
        ("Cash","Cash"),
        ("Online","Online"),
    ] 
    CLIENT_CHOICES = [("","All")] + list(Client.objects.values_list("clientname", "clientname"))
    BRANCH_CHOICES = [("","All")] + list(Branch.objects.values_list("branchname", "branchname"))

    paidby=forms.CharField(required=False,label="Paid By:")
    paidon = forms.DateField(required=False,widget=forms.DateInput(attrs={'type': 'date'}),label="Paid On:")

    clientname = forms.ChoiceField(required=False,label="Clientname:",choices=CLIENT_CHOICES)
    branchname = forms.ChoiceField(required=False,label="Branchname:",choices=BRANCH_CHOICES)


    
class paymenteditform(forms.ModelForm):
    ptype_values=[
        ("Cash","Cash"),
        ("Online","Online"),
    ]  
    academicyearid=forms.IntegerField(label="Academicyearid",required=False)
    amount=forms.IntegerField(label="Amount",required=False)        
    paidon=forms.DateField(label="paidon",
                           widget=forms.DateInput(attrs={'type': 'date'}),
                           initial=datetime.date.today,required=False)
    paidtype=forms.ChoiceField(label="Paidtype",choices=ptype_values,required=False)
    paidby=forms.CharField(label="Paidby",required=False)
    recievedby=forms.CharField(label="Recievedby",required=False)
    comments=forms.CharField(label="Comments",widget=forms.Textarea(attrs={'rows':4,'cols':20}),required=False)

    hidden_clientname=forms.CharField(label="Clientname:",
                             required=False,
                             widget=forms.HiddenInput()
                             )
    hidden_branchname=forms.CharField(label="Branchname:",
                             required=False,
                            widget=forms.HiddenInput()
                             )
    hidden_paidon=forms.CharField(label="Paid On:",
                             required=False,
                             widget=forms.HiddenInput()
                             )
    hidden_paidby=forms.CharField(label="Paid By:",
                             required=False,
                            widget=forms.HiddenInput()
                             )

    def clean_paidon(self):
       data = self.cleaned_data.get('paidon')
       today = date.today()
       if data and data > today:
        raise forms.ValidationError("Enter a date less than the current date")
       return data

    class Meta: 
        model=Payment
        fields='__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
 
        if 'clientname' in self.fields:
            self.fields['clientname'].label_from_instance = \
                lambda obj: f"{obj.clientname}"
            self.fields['clientname'].required = False
    
        # branch foreign key dropdown (only if present in model)
        if 'branchname' in self.fields:
            self.fields['branchname'].label_from_instance = \
                lambda obj: f"{obj.branchname}"
            self.fields['branchname'].required = False
       
#Call form
class CallForm(forms.ModelForm):
    status_type=[
        ("Pending","Pending"),
        ("Clear","Clear"),
    ]
    callon=forms.DateField(label="Callon",
                           widget=forms.DateInput(attrs={'type': 'date'}),
                           initial=datetime.date.today 
                        ,required=False)
    subject=forms.CharField(label="Subject",required=False)
    calledby=forms.CharField(label="Calledby",required=False)
    recievedby=forms.CharField(label="Recievedby",required=False)
    status=forms.CharField(label="Status",widget=forms.RadioSelect(choices=status_type),required=False)
    resolvedby=forms.CharField(label="Resolved by",required=False)
    description=forms.CharField(label="Description",widget=forms.Textarea(attrs={"rows":4,"cols":20}),required=False)

    def clean_callon(self):
       data = self.cleaned_data.get('callon')
       today = date.today()
       if data and data > today:
        raise forms.ValidationError("Enter a date less than the current date")
       return data
    
    class Meta:
        model=Call
        fields="__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
 
        if 'clientname' in self.fields:
            self.fields['clientname'].label_from_instance = \
                lambda obj: f"{obj.clientname}"
            
    
        # branch foreign key dropdown (only if present in model)
        if 'branchname' in self.fields:
            self.fields['branchname'].label_from_instance = \
                lambda obj: f"{obj.branchname}"
            #self.fields['branchname'].required = False

class callSearchForm(forms.Form):
    CLIENT_CHOICES = [("","All")] + list(Client.objects.values_list("clientname", "clientname"))
    BRANCH_CHOICES = [("","All")] + list(Branch.objects.values_list("branchname", "branchname"))

    callon = forms.DateField(required=False,widget=forms.DateInput(attrs={'type': 'date'}),label="Call On:")
    status = forms.ChoiceField( 
        choices=[
            ('', 'All'),
            ('Pending', 'Pending'),
            ('Clear', 'Clear'),
        ],widget=forms.RadioSelect,required=False,label="Status:")

    clientname = forms.ChoiceField(required=False,label="Clientname:",choices=CLIENT_CHOICES)
    branchname = forms.ChoiceField(required=False,label="Branchname:",choices=BRANCH_CHOICES)

 


class calleditform(forms.ModelForm):
    status_type=[
        ("Pending","Pending"),
        ("Clear","Clear"),
    ]
    callon=forms.DateField(label="Callon",
                           widget=forms.DateInput(attrs={'type': 'date'}),
                           initial=datetime.date.today
                           ,required=False
                            
                           )
    subject=forms.CharField(label="Subject",required=False)
    calledby=forms.CharField(label="Calledby",required=False)
    recievedby=forms.CharField(label="Recievedby",required=False)
    status=forms.CharField(label="Status",widget=forms.RadioSelect(choices=status_type),required=False)
    resolvedby=forms.CharField(label="Resolved by",required=False)
    description=forms.CharField(label="Description",widget=forms.Textarea(attrs={"rows":4,"cols":20}),required=False)

    hidden_clientname=forms.CharField(label="Client Name:",
                             required=False,
                             widget=forms.HiddenInput()
                             )
    hidden_branchname=forms.CharField(label="Branch Name:",
                             required=False,
                             widget=forms.HiddenInput()
                             )
    hidden_callon=forms.CharField(label="Call On:",
                             required=False,
                             widget=forms.HiddenInput()
                             )
    hidden_status=forms.CharField(label="Status:",
                            required=False,
                            widget=forms.HiddenInput()
                             )
    
    def clean_callon(self):
       data = self.cleaned_data.get('callon')
       today = date.today()
       if data and data > today:
        raise forms.ValidationError("Enter a date less than the current date")
       return data
    
    class Meta:
        model=Call
        fields="__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
 
        if 'clientname' in self.fields:
            self.fields['clientname'].label_from_instance = \
                lambda obj: f"{obj.clientname}"
            self.fields['clientname'].required = False

        # branch foreign key dropdown (only if present in model)
        if 'branchname' in self.fields:
            self.fields['branchname'].label_from_instance = \
                lambda obj: f"{obj.branchname}"
            self.fields['branchname'].required = False


class LoginForm(forms.Form):
    userid = forms.CharField(label='User Id', max_length=255)
    password = forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model=User
        fields="__all__"
