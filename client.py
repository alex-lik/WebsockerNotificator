import os
import sys
import re
import time
import base64
import websocket
import signal

running = True  # Флаг, чтобы контролировать работу приложения


def get_int(message):
	""" Возрврат числа из сообщения """
	try: return int(re.sub('\D', '', message))
	except: return None	# TODO Сделать обработку ошибок
	

def on_message(ws, message):

	if '🔄' in message: track = 'reenter.mp3'                       # Надо перевыдать
	elif '🟡' in message: track = 'new_order.mp3'                   # Новый заказ
	elif '✅' in message: track =  None # 'complete.mp3'                    # Заказ выполнен
	elif '🕐' in message: track = 'pre-order.mp3'                   # Предвал
	elif '♻️' in message: track = 'search.mp3'                      # Выдаётся
	elif '🟢' in message: track = 'car_found.mp3'                   # Машина найдена
	elif '🟩' in message: track = 'order.mp3'                       # Заказ выполняется
	elif '🚫🚫🚫🚫🚫'in message: track = 'cancel_after_found.mp3' # Отмена
	elif '🚫🚫🚫'in message: track = 'cancel_after_found.mp3'      # Отмена
	elif '🚫'in message: track = 'cancel.mp3'                       # Отмена

	elif '🔳' in message: track = 'strange.mp3'                     #
	elif '❎' in message: track = 'strange.mp3'                     # Статус закрытого но заказ не закрыт
	elif '🔲'in message: track = 'strange.mp3'                      #
	elif '🔴' in message: track = 'strange.mp3'                     # Просчет, так не должно быть
	elif '%' in message:
		val = get_int(message)
		if val:
			if val <= 25: track = 'very_bad.mp3'
			elif val <= 50: track = 'bad.mp3'
			elif val <= 70: track = 'normal.mp3'
			elif val <= 90: track = 'good.mp3'
			elif val <= 100: track = 'very_good.mp3'
			else: track = None
	else: track = None
	

	play(track)



def on_error(ws, error):
	# print(f"Error: {error}")
	pass

def on_close(ws, close_status_code, close_msg):
	pass
	# print(f"Connection closed: {close_msg}")

def on_open(ws):
	print("Opened connection")

def get_credentials():
	username = 'azaz'
	password = 'azaz123!@#qwePA777'
	return username, password

def play(track):
	if not track:
		print('not_track')
		return
	try:
		# os.system(f'play-audio {track}')
		print(f"Playing: {track}")

	except Exception as ex:
		print(f"Error playing audio: {ex}")

def stop_application(signum, frame):
	sys.exit(1)

def stop_application(signum, frame):
	sys.exit(1)

def main():
	signal.signal(signal.SIGINT, stop_application)  # Перехватываем сигнал Ctrl+C
	while True:
		try:
			websocket.enableTrace(False)
			username, password = get_credentials()
			ws = websocket.WebSocketApp("ws://api.flytaxi.com.ua/ws",
										 on_open=on_open,
										 on_message=on_message,
										 on_error=on_error,
										 on_close=on_close,
										 header={"Authorization": f"Basic {base64.b64encode(f'{username}:{password}'.encode()).decode('utf-8')}"})
			ws.run_forever(reconnect=20, ping_interval=5)  # Оставляем постоянное подключение без автоматической перезагрузки
		except Exception as ex:
			print(f"Exception: {ex}")
			time.sleep(30)  # Подождите некоторое время перед повторной попыткой подключения

if __name__ == "__main__":
	main()
