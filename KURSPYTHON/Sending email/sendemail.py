import smtplib

Email_nadawcy = "filo9bro@gmail.com"
Password = input("Podaj hasło do konta: ")
Email_adressata = "filo9bro@gmail.com"
subject = "TEST"
msg = " HELLO WORLD!!!"


try:
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(Email, Password)
    message = "Subject:{} \n\n{}".format(subject, msg)
    server.sendmail(Email_nadawcy, Email_adresata, message)
    server.quit()
    print("Succes: Email was sended")
except:
    print("Failure: Email wasn't sended")