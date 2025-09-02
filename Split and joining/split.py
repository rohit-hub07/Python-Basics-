str = "a, b,c"
print(f"before splitting: {str}")

split = str.split(",")
print(f"After splitting: {split}")

result = ",".join(split)

print(result)