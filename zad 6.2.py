import datetime
import time

today = datetime.datetime.now()
date_to_end_year = datetime.date(today.year, 12, 31)
date_from_new_year = datetime.date(today.year,1,1)
print(f'Dzisiaj jest: {today}')
print(f'Format daty 1: {today.strftime('%Y/%m/%d %H:%M:%S')}')
print(f'Format daty 2: {today.strftime('%y/%B/%d %I:%M:%S %p')}')
print(f'Ilość dni do końca roku: {(date_to_end_year - today.date()).days} dni')
print(f'Ilość dni od początku roku: {(today.date() - date_from_new_year).days} dni')
print(f'Dziś jest: {today.strftime('%D,%M,%d, %Y')}')
print(f'Numer tygodnia: {today.strftime("%U")}')

