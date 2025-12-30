from time import perf_counter

def time_decorator(func):
	def wrapper(*args, **kwargs):
		start = perf_counter()
		result = func(*args, **kwargs)
		end = perf_counter()
		result_time = round(end - start,7)
		print(f'Время выполнения {func.__name__}: {result_time}')
		return result
	return wrapper
import re
def get_value(message):
	try:
		return int(re.sub('\D', '', message))
	except Exception as EX:
		return None
@time_decorator
def v1(val):
	print(val, type(val))
	if val in range(1,25): print('very bad')
	elif val in range(26,50): print('bad')
	elif val in range(51,70): print('normal')
	elif val in range(71,90): print('good')
	elif val in range(91,100): print('very good')
@time_decorator
def v2(val):
	if val in set(range(1,25)): print('very bad')
	elif val in list(range(26,50)): print('bad')
	elif val in list(range(51,70)): print('normal')
	elif val in list(range(71,90)): print('good')
	elif val in list(range(91,100)): print('very good')
@time_decorator
def v3(val):
	if val <= 25: print('very bad')
	elif val > 25 and val <= 50: print('bad')
	elif val > 50 and val <= 70: print('normal')
	elif val > 70 and val <= 90: print('good')
	elif val > 90 and val <= 100: print('very good')
@time_decorator
def v4(val):
    if val <= 25: 
        print('very bad')
    elif val <= 50: 
        print('bad')
    elif val <= 70: 
        print('normal')
    elif val <= 90: 
        print('good')
    elif val <= 100: 
        print('very good')
@time_decorator
def v5(val):
    thresholds = [(25, 'very bad'), (50, 'bad'), (70, 'normal'), (90, 'good'), (100, 'very good')]
    for threshold, message in thresholds:
        if val <= threshold:
            print(message)
            break

message = '5%'

val = get_value(message)
print(val)
v1(val)
v2(val)
v3(val)
v4(val)
v5(val)	