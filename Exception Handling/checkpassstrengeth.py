def check_pass(password):
  if(len(password) < 8):
    raise Exception('Password must be atleast of 8 chars')
  print(f"pass: {password}")

try:
  password = input("Enter pass: ")
  check_pass(password)

except Exception as e:
  print(e)