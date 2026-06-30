from normalizers.email import normalize_email

emails = [
    "Tanvi@gmail.com",
    " TANVI@GMAIL.COM ",
    "tanvi@gmail.com"
]

for email in emails:
    print(email, "->", normalize_email(email))