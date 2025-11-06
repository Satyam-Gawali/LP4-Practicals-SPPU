import email

with open('email.eml', 'rb') as f:
    msg = email.message_from_binary_file(f)

print("Headers Found:")
for key, value in msg.items():
    print(f"{key}: {value}")

spf = msg.get('Received-SPF', 'Not found')
dkim = msg.get('DKIM-Signature', 'Not found')

print(f"\nSPF: {spf}")
print(f"DKIM: {dkim}")
