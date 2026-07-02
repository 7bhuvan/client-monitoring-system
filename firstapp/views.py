from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.template import loader
from .forms import ClientForm,BranchForm,PaymentForm,CallForm,clienteditform,brancheditform,paymenteditform,calleditform,ClientSearchForm,branchSearchForm,paymentSearchForm,callSearchForm,LoginForm
from .models import Client,Branch,Payment,Call,Student,Subject,Subjectwise_students,Login,User
from django.urls import reverse
from django.db.models import Q
from datetime import datetime
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login
from .decorators import session_login_required
from django.core.paginator import Paginator

@session_login_required
def displayhtml(request):   
    template=loader.get_template("masters.html")
    return HttpResponse(template.render())


@session_login_required
def addclientfun(request):
    if request.method == "POST":

        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()

            messages.success(request, "Client saved successfully.")

            return redirect("clientlist")
    else:
        form = ClientForm()

    context = {
        "form": form,
    }

    template = loader.get_template("addclient.html")
    return HttpResponse(template.render(context, request))

@session_login_required
def clientlistfun(request):
    clients = Client.objects.all()
    sfilter = Q()
    efilter = Q()
    
    sfilter1=""
    clientname=""
    status=""

    if request.method == "POST":
        form = ClientSearchForm(request.POST)
        if form.is_valid():
            clientname = form.cleaned_data.get("clientname")
            status = form.cleaned_data.get("status")
            hasbranch=form.cleaned_data.get("hasbranch")

            return redirect(f"{reverse('clientlist')}?clientname={clientname}&status={status}&hasbranch={hasbranch}")

            if clientname:
                sfilter &= Q(clientname__icontains=clientname)

            if status:
                sfilter &= Q(status=status)

            if hasbranch == "True":
                efilter &= Q(hasbranch=True)

            elif hasbranch == "False":
                efilter &= Q(hasbranch=False)

            clients = clients.filter(sfilter)
            sfilter1 = Client.objects.filter(sfilter)
        

    else:
        form = ClientSearchForm(request.GET)


        clientname =request.GET.get("clientname","")
        status=request.GET.get("status","")
        hasbranch=request.GET.get("hasbranch","")


        if clientname:
                efilter &= Q(clientname__icontains=clientname)

        if status:
                efilter &= Q(status=status)
        if hasbranch:
                 efilter &= Q(hasbranch=hasbranch)


        clients = clients.filter(efilter)
        
    paginator = Paginator(clients, 5)

    page_number = request.GET.get('page')
    clients = paginator.get_page(page_number)
        #print("Total records:", clients.paginator.count)
        #print("Current page records:", len(clients))
    
    context = {
        "form": form,
        "clients": clients,
        "sfilter1": sfilter1,
        "clientname": clientname,
        "hasbranch":hasbranch,
        "status": status,
    }
    template=loader.get_template("clientlist.html")
    return HttpResponse(template.render(context,request))

#Client edit fun
@session_login_required
def clienteditfun(request,rid):
    member = Client.objects.get(clientid=rid)
   
    if request.method=='POST':
        form = clienteditform(request.POST, instance=member)
        if form.is_valid():
            hidden_clientname = form.cleaned_data.get("hidden_clientname")
            hidden_status=form.cleaned_data.get("hidden_status")
            hidden_hasbranch=form.cleaned_data.get("hidden_hasbranch")

        query_string = (
            f"?clientname={hidden_clientname}"
            f"&status={hidden_status}"
            f"&hasbranch={hidden_hasbranch}"

        ) 


        
        form.save()
        messages.success(request, "Client edited successfully.")
        return redirect(reverse('clientlist')+query_string) 
    else:  
        form = clienteditform(instance=member)


        hidden_clientname =request.GET.get("editclientname","")
        hidden_status=request.GET.get("editstatus","")
        hidden_hasbranch=request.GET.get("edithasbranch","")




        form.fields['hidden_clientname'].initial=hidden_clientname 
        form.fields['hidden_status'].initial=hidden_status
        form.fields['hidden_hasbranch'].initial=hidden_hasbranch

        context={
        "form":form,
        "hidden_status":hidden_status
        }
        template=loader.get_template("addclient.html")
        return HttpResponse(template.render(context,request))

@session_login_required
def clientdeletefun(request, rid):
    client = Client.objects.get(clientid=rid)
    client.delete()
    messages.success(request, "Client deleted successfully.")
    return redirect("clientlist")

@session_login_required
def branchaddfun(request):
    if request.method == "POST":
        form=BranchForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Branch saved successfully.")
            return redirect("branchlist")
    else:
        form=BranchForm()

    context={
            "form":form
        }
    template=loader.get_template("addbranch.html")
    return HttpResponse(template.render(context,request))

@session_login_required
def branchlistfun(request):
    branches=Branch.objects.all()
    form1 = branchSearchForm()
    sfilter = Q()
    efilter= Q()
    
    branchname=""
    status=""
    sfilter1=""
    if request.method=='POST':
        branchname=request.POST.get("branchname")
        clientname=request.POST.get("clientname")
        status=request.POST.get("status")

        form = branchSearchForm(request.POST)
        if form.is_valid():
            branchname = form.cleaned_data.get("branchname")
            clientname=form.cleaned_data.get("clientname")
            status=form.cleaned_data.get("status")
            return redirect(f"{reverse('branchlist')}?branchname={branchname}&status={status}&clientname={clientname}")

            if branchname:
                 sfilter &=Q(branchname__icontains=branchname)
            if clientname:
                 sfilter &=Q(clientname__clientname__icontains=clientname)
            if status:
                sfilter &=Q(status=status)

            branches=branches.filter(sfilter)
        

    else:
       
        form = branchSearchForm(request.GET)

        branchname=request.GET.get("branchname","") 
        clientname=request.GET.get("clientname","")
        status=request.GET.get("status","")
           
        if branchname:
                 efilter &=Q(branchname__icontains=branchname)
        if clientname:
             efilter &=Q(clientname__clientname__icontains=clientname)
        if status:
                 efilter &=Q(status=status)

        branches=branches.filter(efilter)
    paginator = Paginator(branches, 5)

    page_number = request.GET.get('page')
    branches = paginator.get_page(page_number)
    context = {
        "form": form,
        "form1":form1,
        "branches": branches,
        "branchname":branchname,
        "clientname":clientname,
        "status":status,
    }
    template=loader.get_template("branchlist.html")
    return HttpResponse(template.render(context,request))

@session_login_required
def brancheditfun(request,rid):
    member = Branch.objects.get(branchid=rid)
 
    if request.method=='POST':
        form = brancheditform(request.POST, instance=member)
        if form.is_valid():
            hidden_branchname = form.cleaned_data.get("hidden_branchname")
            hidden_clientname = form.cleaned_data.get("hidden_clientname")
            hidden_status=form.cleaned_data.get("hidden_status")
        query_string = (
            f"?branchname={hidden_branchname}"
            f"&clientname={hidden_clientname}"
            f"&status={hidden_status}"
        )       
        form.save()
        messages.success(request, "Branch edited successfully.")
        return redirect(reverse("branchlist")+query_string)
    else:
        form = brancheditform(instance=member)


        #Reading
        hidden_branchname=request.GET.get("editbranchname","")
        hidden_clientname=request.GET.get("editclientname","")
        hidden_status=request.GET.get("editstatus","")

        #Storing
        form.fields['hidden_branchname'].initial=hidden_branchname
        form.fields['hidden_clientname'].initial=hidden_clientname
        form.fields['hidden_status'].initial=hidden_status

        context={
        "form":form,
        "hidden_status":hidden_status,
        }
        template=loader.get_template("addbranch.html")
        return HttpResponse(template.render(context,request))

@session_login_required
def branchdeletefun(request, rid):
    branch = Branch.objects.get(branchid=rid)
    branch.delete()
    messages.success(request, "Branch deleted successfully.")
    return redirect("branchlist")

@session_login_required
def paymentaddfun(request):
    if request.method=="POST":
        form=PaymentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Payment saved successfully.")
            return redirect("paymenthistory")
    else:
        form=PaymentForm()

    template=loader.get_template("addpayment.html")
    context={
            "form":form
        }
    return HttpResponse(template.render(context,request))

@session_login_required
def  paymentlistfun(request):

    clientname=""
    branchname=""
    paidby=""
    paidon=""
    sfilter1=""
    payments=Payment.objects.all()
    sfilter=Q()
    efilter=Q()

    if request.method=="POST": 
        form = paymentSearchForm(request.POST)
        paidon=request.POST.get("paidon")
        if form.is_valid():
        
            clientname = form.cleaned_data.get("clientname")
            branchname = form.cleaned_data.get("branchname")
            paidby=form.cleaned_data.get("paidby")
            return redirect(f"{reverse('paymenthistory')}?branchname={branchname}&clientname={clientname}&paidby={paidby}&paidon={paidon}")
            

            if clientname:
                sfilter &= Q(clientname__clientname__icontains=clientname) 
            if branchname:
                sfilter &= Q(branchname__branchname__icontains=branchname)
            if paidby:
                sfilter &= Q(paidby__icontains=paidby)
            if paidon:
                sfilter &= Q(paidon=paidon)

        payments=payments.filter(sfilter)
        sfilter1=Payment.objects.filter(sfilter)
    else:
        form=paymentSearchForm(request.GET)
        
        clientname =request.GET.get("clientname","")
        branchname =request.GET.get("branchname","")
        paidon =request.GET.get("paidon","")
        paidby =request.GET.get("paidby","")



        if paidon in [None, "", "None"]:
                paidon = None 

        
        if clientname:
                efilter &= Q(clientname__clientname__icontains=clientname) 
        if branchname:
                efilter &= Q(branchname__branchname__icontains=branchname)
        if paidby:
                efilter &= Q(paidby__icontains=paidby)
        if paidon:
                efilter &= Q(paidon=paidon)

        payments=payments.filter(efilter)
    paginator = Paginator(payments, 5)

    page_number = request.GET.get('page')
    payments = paginator.get_page(page_number)
    context = {
        "form": form,
        "payments":payments,
        "clientname":clientname,
        "branchname":branchname,
        "paidby":paidby,
        "paidon":paidon,
        "sfilter1":sfilter1,
    }
    template=loader.get_template("paymentlist.html")
    return HttpResponse(template.render(context,request))

@session_login_required
def paymenteditfun(request,rid):
    member = Payment.objects.get(paymentid=rid)
    if request.method=='POST':
        form = paymenteditform(request.POST, instance=member)
        if form.is_valid():
            hidden_clientname = form.cleaned_data.get("hidden_clientname")
            hidden_branchname = form.cleaned_data.get("hidden_branchname")
            hidden_paidon = form.cleaned_data.get("hidden_paidon")
            hidden_paidby = form.cleaned_data.get("hidden_paidby")
        query_string = (
            f"?clientname={hidden_clientname}"
            f"&branchname={hidden_branchname}"
            f"&paidon={hidden_paidon}"
            f"&paidby={hidden_paidby}"
        )
        form.save()
        messages.success(request, "Payment edited successfully.")
        return redirect(reverse("paymenthistory")+query_string)
    else:  
        form = paymenteditform(instance=member)

        hidden_clientname =request.GET.get("editclientname","")
        hidden_branchname =request.GET.get("editbranchname","")
        hidden_paidon =request.GET.get("editpaidon","")
        hidden_paidby =request.GET.get("editpaidby","")
      



        form.fields['hidden_clientname'].initial=hidden_clientname
        form.fields['hidden_branchname'].initial=hidden_branchname
        form.fields['hidden_paidon'].initial=hidden_paidon
        form.fields['hidden_paidby'].initial=hidden_paidby
        context={
        "form":form,
        "hidden_paidby":hidden_paidby,
        "hidden_paidon":hidden_paidon,
        }
        template=loader.get_template("addpayment.html")
        return HttpResponse(template.render(context,request))

def paymentdeletefun(request, rid):
    payment = Payment.objects.get(paymentid=rid)
    payment.delete()
    messages.success(request, "Payment deleted successfully.")
    return redirect("paymenthistory")

@session_login_required
def addcallfun(request):
    if request.method=="POST":
        form=CallForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Call saved successfully.")
            return redirect("calllogs")
    else:
        form=CallForm()

    template=loader.get_template("addcall.html")
    context={
            "form":form,
        }
    return HttpResponse(template.render(context,request))

@session_login_required
def calllistfun(request):
    sfilter = Q()
    efilter = Q()
    sfilter1 = ""
    clientname = ""
    branchname = ""
    status = ""

    if request.method == "POST":
        form = callSearchForm(request.POST)
        callon = request.POST.get("callon")
        if form.is_valid():
            

            clientname = form.cleaned_data.get("clientname")
            branchname = form.cleaned_data.get("branchname")
            
            status = form.cleaned_data.get("status")
            return redirect(f"{reverse('calllogs')}?branchname={branchname}&clientname={clientname}&callon={callon}&status={status}")

            if clientname:
                sfilter &= Q(clientname__clientname__icontains=clientname)
            if branchname:
                sfilter &= Q(branchname__branchname__icontains=branchname)
            if callon:
                sfilter &= Q(callon=callon)
            if status:
                sfilter &= Q(status=status)

            calllogs = Call.objects.filter(sfilter) 
            sfilter1 = calllogs
    else:
        form = callSearchForm(request.GET)

        clientname =request.GET.get("clientname","")
        branchname = request.GET.get("branchname","")
        callon = request.GET.get("callon","")
        status = request.GET.get("status","")

        if callon in [None, "", "None"]:
                callon = None 
        if clientname:
                efilter &= Q(clientname__clientname__icontains=clientname)
        if branchname:
                efilter &= Q(branchname__branchname__icontains=branchname)
        if callon:
                efilter &= Q(callon=callon)
        if status:
                efilter &= Q(status=status) 

        calllogs = Call.objects.filter(efilter) 
    paginator = Paginator(calllogs, 5)

    page_number = request.GET.get('page')
    calllogs = paginator.get_page(page_number)      
 
    context = {
        "form": form,
        "calllogs": calllogs,
        "clientname": clientname,
        "branchname": branchname,
        "status": status,
        "callon":callon,
        "sfilter1": sfilter1,
    }

    template = loader.get_template("calllist.html")
    return HttpResponse(template.render(context, request))

@session_login_required
def calldeletefun(request, rid):
    call = Call.objects.get(callid=rid)
    call.delete()
    messages.success(request, "Call deleted successfully.")
    return redirect("calllogs")

@session_login_required
def calleditfun(request,rid):
    member = Call.objects.get(callid=rid)
    editclientname = request.GET.get('editclientname')
    if request.method=='POST':
        form = calleditform(request.POST, instance=member)
        if form.is_valid():
            hidden_clientname = form.cleaned_data.get("hidden_clientname")
            hidden_branchname = form.cleaned_data.get("hidden_branchname")
            hidden_callon = form.cleaned_data.get("hidden_callon")
            hidden_status = form.cleaned_data.get("hidden_status")

            query_string = (
                f"?clientname={hidden_clientname}"
                f"&branchname={hidden_branchname}"
                f"&callon={hidden_callon}"
                f"&status={hidden_status}"
            )
            form.save()
            messages.success(request, "Call edited successfully.")
            return redirect(reverse('calllogs')+query_string)
    else:  
        form = calleditform(instance=member)
        hidden_clientname =request.GET.get("editclientname","")
        hidden_branchname = request.GET.get("editbranchname","")
        hidden_callon = request.GET.get("editcallon","")
        hidden_status = request.GET.get("editstatus","")

        form.fields['hidden_clientname'].initial=hidden_clientname
        form.fields['hidden_branchname'].initial=hidden_branchname
        form.fields['hidden_callon'].initial=hidden_callon   
        form.fields['hidden_status'].initial=hidden_status

        context={
        "form":form,
        "hidden_status":hidden_status,
        "hidden_callon":hidden_callon,
        }
        template=loader.get_template("addcall.html")
        return HttpResponse(template.render(context,request))

@session_login_required
def clienttobranchfun(request,rid):
    branches=Branch.objects.all()
    client_name = Client.objects.get(clientid=rid).clientname
    form1 = branchSearchForm()
    sfilter = Q()
    efilter= Q()
    if request.method=='POST':      
        branchname=request.POST.get("branchname")
        status=request.POST.get("status")

        form = branchSearchForm(request.POST)
        if form.is_valid():  
            branchname = form.cleaned_data.get("branchname")
            status=form.cleaned_data.get("status")

            if branchname:
                 sfilter &=Q(branchname__icontains=branchname)
            if status:
                sfilter &=Q(status=status)

            branches=branches.filter(sfilter)
            

    else:
        form = branchSearchForm(request.GET)
        branchname=request.GET.get("branchname","") 
        status=request.GET.get("status","")
           
        if client_name:
                efilter &= Q(clientname__clientname__icontains=client_name)
        if branchname:
                 efilter &=Q(branchname__icontains=branchname)
        if status:
                 efilter &=Q(status=status)

        branches=branches.filter(efilter)
        branchname=""
        status=""

    context = {
        "form": form,
        "form1":form1,
        "branches": branches, 
        "branchname":branchname,
        "status":status,
    }
    template=loader.get_template("branchlist.html")
    return HttpResponse(template.render(context,request))

@session_login_required
def student_list(request):
    students = Student.objects.all()
    context={
   
         "students":students,
    }
    template=loader.get_template('studentlist.html')
    return HttpResponse(template.render(context,request))  

@session_login_required
def subject_list(request):
    subjects = Subject.objects.all()
    context={
   
         "subjects":subjects,
    }
    template=loader.get_template('subjectlist.html')
    return HttpResponse(template.render(context,request))

def student_subjects(request, rid): 
    student_obj = Student.objects.get(studentid=rid)

    if request.method == 'POST':   
        subjects_ids = request.POST.getlist('subjects')
        Subjectwise_students.objects.filter(student_id=rid).delete()
        for sub_id in subjects_ids:
            subject = Subject.objects.get(Subjectid=sub_id)
            if sub_id:  
                Subjectwise_students.objects.create(
                    student_id=student_obj,
                    subject_id=subject,
                )
        return redirect("studentlist")

    else:
        selected_subjects = Subjectwise_students.objects.filter(student_id=rid).values_list('subject_id', flat=True)
        student_name = student_obj.studentname 
        all_subjects = Subject.objects.all()   

    context = {
        "student_name": student_name, 
        "subjects": all_subjects,
        "selected_subjects":selected_subjects,
    }
    template=loader.get_template('studentsubject.html')
    return HttpResponse(template.render(context,request))

@session_login_required
def subject_student(request, rid):
    subject_obj = Subject.objects.get(Subjectid=rid)
    subject_name= subject_obj.Subjectname
  
    student_list = Subjectwise_students.objects.select_related('student_id', 'subject_id').filter(subject_id=subject_obj)

    context = {
        'student_list': student_list,
        "subject_name":subject_name, 
    }
    template=loader.get_template('subjectstudent.html') 
    return HttpResponse(template.render(context,request))


def custom_login_view(request):
    next_url = request.GET.get('next') or request.POST.get('next')
    print(request.method,"gggggggggggggggggggggggggggggggggg")
    if request.method == 'POST':
        form = LoginForm(request.POST)
        #test=request.POST.get("userid")
        if form.is_valid():
            input_userid = form.cleaned_data['userid']   # Extract the cleaned (validated) user input
            input_password = form.cleaned_data['password']
            #form.save() 
            print("hellohdhfdgfhdgfhdgjfdgfgdjgfdgjfdgjfdgjfgdjfgdhgf",input_userid)
            try:
                user = User.objects.get(userId=input_userid, password=input_password)
                request.session['userId'] = user.userId
                print("Good Correct")
                return redirect('mypage') 
            except User.DoesNotExist:
                print("Invalid User ID or Password")      
            
                # Save user info in session(login User Data)
            
                #request.session['name'] = user.name
                #request.session['userType'] = user.userType
                #if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                    #return redirect(next_url)
                #else:
             
    else:
        form = LoginForm()
        input_userid="heeelo"
        print("elseeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee")
    

    context = {
        'input_userid': input_userid,
        'form': form , 
        'next': next_url,
    }
    template=loader.get_template('login.html') 
    return HttpResponse(template.render(context,request))


def logout_view(request):
    request.session.flush()
    return redirect('login')
