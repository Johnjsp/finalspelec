from django.db import models

class TestingDatabase(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    registration_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    

class studentsid(models.Model):
    student_id = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email_address = models.EmailField(max_length=100)
    address = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.student_id} "    
    

class studentcontact(models.Model):
    phone_number = models.CharField(max_length=100)
    email_address = models.EmailField(max_length=100)
    address = models.CharField(max_length=100)
    parents_number = models.CharField(max_length=100)
    guardians_number = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.phone_number}"        


class studentpayment(models.Model):
    student_id = models.CharField(max_length=100)
    student_amount = models.CharField(max_length=100)
    payment_date = models.DateField(auto_now_add=False)
    payment_method = models.CharField(max_length=100)
    payment_id = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.student_id}"    
    
class Feedback(models.Model):
    student_feedbackid = models.CharField(max_length=100)
    student_id = models.CharField(max_length=100)
    dept_name = models.CharField(max_length=100)
    student_comment = models.CharField(max_length=100)
    student_rating = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.student_feedbackid} {self.student_id}"   
    

class department(models.Model):
    dept_name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=100)
    student_year = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    phone_number = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.dept_name}"   