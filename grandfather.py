from apscheduler.schedulers.background import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
import pathlib
import datetime as dt
from playsound import playsound

scheduler = BlockingScheduler()
chime_path = pathlib.Path("chime.wav")
melody_path = "melody.wav"

@scheduler.scheduled_job(CronTrigger.from_crontab("0 * * * *"))
def chime():
	print("bong")
	hour = dt.datetime.now().hour % 12
	hour = 12 if hour == 0 else hour
	for i in range(hour):
		# todo add some variance and a longer ending tail
		# todo add melody on 12
		playsound(str(pathlib.Path.cwd() / chime_path))

# todo ui for configurations
# todo add system tray
scheduler.start()