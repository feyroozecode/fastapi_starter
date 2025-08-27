import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings


async def send_email(to_email: str, subject: str, body: str, is_html: bool = False):
    try:
        msg = MIMEMultipart()
        msg['From'] = settings.email_host_user
        msg['To'] = to_email
        msg['Subject'] = subject

        content_type = "html" if is_html else "plain"
        msg.attach(MIMEText(body, content_type))

        server = smtplib.SMTP(settings.email_host, settings.email_port)
        if settings.email_use_tls:
            server.starttls()
        server.login(settings.email_host_user, settings.email_host_password)
        text = msg.as_string()
        server.sendmail(settings.email_host_user, to_email, text)
        server.quit()
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False


def generate_password_reset_email(reset_link: str) -> str:
    return f"""
    <html>
    <body>
        <h2>Password Reset Request</h2>
        <p>You have requested to reset your password. Click the link below to reset your password:</p>
        <p><a href="{reset_link}">Reset Password</a></p>
        <p>This link will expire in 1 hour.</p>
        <p>If you did not request this password reset, please ignore this email.</p>
    </body>
    </html>
    """