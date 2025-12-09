import random
from email.message import EmailMessage
import smtplib
def otp_generation():   
    otp = random.randint(1000,9999)
    return otp
def sending_mail(otp,s_mail, s_password, r_mail):
    mail = EmailMessage()
    mail['To'] = r_mail
    mail['Subject'] = "OTP for verification"
    body = f"Your OTP for verification is {otp}.Please use this."
    mail.set_content(body)  
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(s_mail,s_password)
    server.send_message(mail)
    server.quit()    
    print('OTP sent')   
def otp_verification(otp):
    uotp = int(input('Enter the OTP you received: '))
    if otp == uotp:
        print('Verification successful')
    else:
        print('Verification failed')
        
otp = otp_generation()
receiver = input('enter the mail of receiver: ')
s_mail = "pythonexample704@gmail.com"
s_password = 'fftg prnw vwyo zhoe'
sending_mail(otp,s_mail,s_password,receiver)
otp_verification(otp)