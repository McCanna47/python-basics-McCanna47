'''
  Write a function that receives a number as its argument;
  if the number is divisible by 3, the function should return 'fizz'
  if the number is divisible by 5, the function should return 'buzz'
  if the number is divisible by 3 and 5, the function should return 'fizzbuzz'
  if the value provided was a number but doesn't match any of those criteria, return the number as is.
  if no number was provided or if the value provided wasn't a number, return False.
'''
def fizz_buzz(num):
  if not isinstance(num, (int, float)):
    return False
  if num % 3 == 0 and num % 5 == 0:
    return 'fizzbuzz'
  elif num % 3 == 0:
    return 'fizz'
  elif num % 5 == 0:
    return 'buzz'
  else:
    return num