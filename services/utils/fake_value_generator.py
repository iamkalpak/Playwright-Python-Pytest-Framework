import random
import string
import uuid
import pytz
from datetime import datetime, timedelta
from faker import Faker
from config.base import BaseConfig

class GenerateFakeValuesWrapper:

	def __init__(self):
		self.fake = Faker()
		tz_name = BaseConfig.TIMEZONE
		try:
			self.timezone = pytz.timezone(tz_name)
		except pytz.UnknownTimeZoneError:
			raise ValueError(
				f"Invalid TIMEZONE '{tz_name}' in config/base.py. "
				f"Use an IANA name, e.g. 'Asia/Calcutta'."
			)

	# functions
	# --- strings ---
	def generate_first_name(self) -> str: return self.fake.first_name()

	def generate_last_name(self) -> str: return self.fake.last_name()

	def generate_email(self) -> str: return self.fake.email()

	def generate_password(self, length: int = 16) -> str: return self.fake.password(length)

	def generate_letter(self) -> str: return self.fake.random_letter()

	def generate_random_text(self, chars: int = 20) -> str:
		return self.fake.text(max_nb_chars=max(5, chars))

	# --- numbers ---
	def generate_float(self, min_val: float = 1.0, max_val: float = 10.0, decimals: int = 2) -> float:
		return round(random.uniform(min_val, max_val), decimals)

	def generate_integer(self, min_val: int = 1, max_val: int = 10) -> int:
		return random.randint(min_val, max_val)

	def generate_date(self, date_format="%d/%m/%Y"):
		return self.fake.date_object().strftime(date_format)

	def generate_phone_number(self):
		return self.fake.numerify(text='##########')

	def generate_address(self):
			return self.fake.address()

	def generate_company(self):
			return self.fake.company()

	def generate_job_title(self):
			return self.fake.job()

	# --- dates ---
	def _generate_date_or_time(self, base_start_hours: float, base_end_hours: float,
							   cur_delta_time: float = 0, end_delta_time: float = 0
							   ) -> dict:

		current_tz = self.timezone
		now = datetime.now(current_tz)

		start_dt = now + timedelta(hours=base_start_hours + cur_delta_time)
		end_dt = now + timedelta(hours=base_end_hours + end_delta_time)

		date_part, time_part = self.fake.date_time_between_dates(
			datetime_start=start_dt, datetime_end=end_dt, tzinfo=current_tz
		).strftime("%d%m%Y %H%M").split()

		parsed = datetime.strptime(date_part, "%d%m%Y")
		return {
			"date": date_part,
			"time": time_part,
			# %#d is Windows-only and %-d is Linux-only, so format the day manually
			"formated_date": f"{parsed:%Y %b} {parsed.day}",
		}

# print(GenerateFakeValuesWrapper()._generate_date_or_time(0,0,0,0))

fake_values: GenerateFakeValuesWrapper = GenerateFakeValuesWrapper()