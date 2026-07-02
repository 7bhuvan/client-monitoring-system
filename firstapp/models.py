from django.db import models

# Create your models here.

class Client(models.Model):
    status_values=[
        ("Active","Active"),
        ("Inactive","Inactive"),
    ]
    clientid=models.AutoField(primary_key=True)
    clientname=models.CharField(max_length=100)
    domain=models.CharField(max_length=200,null=True)
    hasbranch=models.BooleanField(default=False)
    login=models.CharField(max_length=200)
    password=models.CharField(max_length=200,null=True)
    contactname=models.CharField(max_length=200,null=True) 
    mobilenum=models.CharField(max_length=15,null=True)
    address=models.CharField(max_length=300,null=True)
    status=models.CharField(max_length=10,choices=status_values,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
          
    def __str__(self):
        return f"{self.clientid}-{self.clientname}-{self.domain}-{self.login}-{self.hasbranch}-{self.mobilenum}-{self.address}-{self.status}-{self.created_at}-{self.updated_at}"
    

class Branch(models.Model):
    status_values=[
        ("Active","Active"),
        ("Inactive","Inactive"),
    ]

    branchid = models.AutoField(primary_key=True)
    clientname = models.ForeignKey(Client, on_delete=models.CASCADE)
    branchname = models.CharField(max_length=200, null=True, blank=True)
    login = models.CharField(max_length=200, null=True, blank=True)
    password = models.CharField(max_length=200, null=True, blank=True)
    status = models.CharField(max_length=10, choices=status_values, null=True, blank=True)
    contactname = models.CharField(max_length=20, null=True, blank=True)
    mobilenum = models.CharField(max_length=20, null=True, blank=True)
    address = models.CharField(max_length=200, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)



    def __str__(self):
        return f"{self.branchid}-{ self.clientname }-{self.branchname}-{self.login}-{self.password}-{self.contactname}-{self.mobilenum}-{self.status}-{self.address}-{self.created_at}-{self.updated_at}"
 
class Payment(models.Model): 
    ptype_values=[
        ("Cash","Cash"),
        ("Online","Online"),
    ]
    paymentid=models.AutoField(primary_key=True)
    clientname=models.ForeignKey(Client,on_delete=models.CASCADE)
    branchname = models.ForeignKey(Branch,on_delete=models.CASCADE,null=True,blank=True)
    academicyearid=models.IntegerField(null=True)
    paidon=models.DateField(null=True)
    amount=models.IntegerField(null=True)
    paidtype=models.CharField(choices=ptype_values,max_length=200,null=True)
    paidby=models.CharField(max_length=100,null=True,blank=True)
    recievedby=models.CharField(max_length=100,null=True,blank=True)
    comments=models.CharField(max_length=200,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.paymentid}-{ self.clientname }-{ self.branchname }-{self.academicyearid}-{self.paidon}-{self.amount}-{self.paidtype}-{self.paidby}-{self.recievedby}-{self.comments}-{self.created_at}-{self.updated_at}"

#call model
class Call(models.Model):
    status_type=[
        ("Pending","Pending"),
        ("Clear","Clear"),
    ]
    callid=models.AutoField(primary_key=True)
    clientname=models.ForeignKey(Client,on_delete=models.CASCADE)
    branchname = models.ForeignKey(Branch,on_delete=models.CASCADE,null=True,blank=True)
    callon=models.DateField(blank=True, null=True)
    subject=models.CharField(max_length=500)
    calledby=models.CharField(max_length=100)
    recievedby=models.CharField(max_length=100)
    status=models.CharField(max_length=10,choices=status_type)
    resolvedby=models.CharField(max_length=200)
    description=models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.callid} -{ self.clientname }-{ self.branchname}- {self.callon} - {self.subject} - {self.calledby} - {self.recievedby} - {self.status} - {self.resolvedby} - {self.description} - {self.created_at} - {self.updated_at}"

class Student(models.Model):
    studentid=models.AutoField(primary_key=True)
    studentname = models.CharField(max_length=100)     

    def __str__(self):
        return f"{self.studentid} - {self.studentname}"

class Subject(models.Model):
    Subjectid=models.AutoField(primary_key=True)  
    Subjectname=models.CharField(max_length=100)

    def __str__(self):
        return f"{self.Subjectid}-{self.Subjectname}"

class Subjectwise_students(models.Model):         
    seqid=models.AutoField(primary_key=True)
    student_id=models.ForeignKey(Student,
                                    on_delete=models.CASCADE,
                                    ) 
    subject_id=models.ForeignKey(Subject,
                                    on_delete=models.CASCADE,
                                   ) 
    
    def __str__(self): 
            return f"{self.student_id} - {self.subject_id}"
    
class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)

    def __str__(self):
        return f"{self.username}-{self.password}"


class User(models.Model):
    USER_TYPE_CHOICES=[
        ('Admin', 'Admin'),
        ('Sadmin', 'Sadmin'),
        ('Clerk', 'Clerk'),      
    ]

    seqUserId = models.AutoField(primary_key=True)
    userId = models.CharField(max_length=255)
    password = models.CharField(max_length=255)
    name = models.CharField(max_length=255,null=True)
    userType = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, null=True, blank=True,default='Admin')

    def __str__(self):
       return f"{self.seqUserId} -{self.userId}-{self.password}-{self.name}" 