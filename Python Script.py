import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.mime.text import MIMEText

msg = MIMEMultipart()
msg['From'] = 'examcell@csice.edu.in'
msg['To'] = 'target@csice.edu.in'
msg['Subject'] = '⚠️ Internal Marks Submission Review Required'

body = "Dear Faculty,\n\nPlease review the attached internal marks sheet before 4:30 PM today.\n\nRegards,\nExam Cell"
msg.attach(MIMEText(body, 'plain'))

with open("Internal_Assessment_Update.zip", "rb") as f:
    part = MIMEApplication(f.read(), Name="Internal_Assessment_Update.zip")
    part['Content-Disposition'] = 'attachment; filename="Internal_Assessment_Update.zip"'
    msg.attach(part)

server = smtplib.SMTP("smtp.mailtrap.io", 2525)
server.starttls()
server.login("your_mailtrap_username", "your_mailtrap_password")
server.sendmail("examcell@csice.edu.in", "target@csice.edu.in", msg.as_string())
server.quit()
