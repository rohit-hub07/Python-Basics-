profile = {
  'name': 'demo',
  'age': 100,
  'salary': 25000.0
}

age = profile.get('age', 'Not found') #not found will trigger when the age or the given key is not present in our dictionary

print(age)