from normalizers.phone import normalize_phone

phones = [
    "+91 9876543210",
    "9876543210",
    "+91-9876543210",
    "98765 43210"
]

for phone in phones:
    print(phone, "->", normalize_phone(phone))