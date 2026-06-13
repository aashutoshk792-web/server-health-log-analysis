import smtplib
from email.message import EmailMessage


def send_email(subject, body):

    sender_email = "aashutoshk792@gmail.com"

    sender_password = "vdhw pcyi jypq grqg"

    receiver_email = "aashutoshk792@gmail.com"

    msg = EmailMessage()

    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    msg.set_content(body)

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465
    ) as smtp:

        smtp.login(
            sender_email,
            sender_password
        )

        smtp.send_message(msg)

    print("Email Sent Successfully")


if __name__ == "__main__":

    send_email(
        "Server Health Test",
        "Congratulations! Email Alert System is Working."
    )