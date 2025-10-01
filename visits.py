import requests
from datetime import datetime, timedelta

visits_url = "https://mapi.itstep.org/v1/mystat/aqtobe/statistic/attendance?period=month"
headers = {
    "Authorization": "Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJodHRwczpcL1wvYXV0aC5pdHN0ZXAub3JnXC9hcGlcL2F1dGhcL2xvZ2luIiwiaWF0IjoxNzU5MzI1Nzc2LCJleHAiOjE3NTk5MzA1NzYsIm5iZiI6MTc1OTMyNTc3NiwianRpIjoiWGNnN3Z1VG0zQ3FjZTN4RSIsInN1YiI6MTc1OSwiaWQiOjE3NTksImlkX3VzZXJfc3RvcmFnZSI6ODYzMDcyMCwiZW1haWwiOiJlLm4uYWl6aGFyaWtvdkBtYWlsLnJ1IiwidXNlcm5hbWUiOiJhanpoYV9lbjkxIiwibmFtZSI6Ilx1MDQxNVx1MDQzYlx1MDQzNFx1MDQzZVx1MDQ0MSBcdTA0MTBcdTA0MzlcdTA0MzZcdTA0MzBcdTA0NDBcdTA0NGJcdTA0M2FcdTA0M2VcdTA0MzIiLCJicmFuY2hfaWQiOjM5OCwicHJvamVjdF9pZCI6NTAsImxhbmciOiIiLCJwcm9maWxlIjoic3R1ZGVudCIsIm1vZHVsZSI6Im15c3RhdCIsImJyYW5jaF9hbGlhcyI6ImFxdG9iZSJ9.58EIAsvqART1-qx48-sqPQrqDAu4z9R1622W6YpGscI",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
}

start_date = datetime.strptime("2025-08-24", "%Y-%m-%d")
end_date = datetime.strptime("2025-09-24", "%Y-%m-%d")


months = set()

current_date = start_date
while current_date <= end_date:
    month_str = current_date.strftime("%Y-%m")
    months.add(month_str)
    
    current_date += timedelta(days=1)


sorted_months = sorted(months)


response = requests.get(visits_url, headers=headers)

if response.status_code == 200:
    data = response.json()

    
    
    target_months = set(sorted_months)  

    all_data = data["data"]

    for year, months in all_data.items():
        for month, days in months.items():
            y_m = f"{year}-{month.zfill(2)}"
            if y_m in target_months:
                for day, info in days.items():
                    visits = info.get("visits", [])
                    


else:
    print("Ошибка:", response.status_code, response.text)

from datetime import datetime, timedelta


start_date = datetime.strptime("2025-08-24", "%Y-%m-%d")
end_date = datetime.strptime("2025-09-24", "%Y-%m-%d")


total_lessons = 0
attended_lessons = 0
missed_lessons = 0


all_data = data["data"]

for year, months in all_data.items():
    for month, days in months.items():
        for day, info in days.items():
            
            try:
                current_date = datetime.strptime(f"{year}-{month.zfill(2)}-{day.zfill(2)}", "%Y-%m-%d")
            except ValueError:
                continue  

            
            if start_date <= current_date <= end_date:
                visits = info.get("visits", [])
                for visit in visits:
                    was = visit.get("was")
                    if was == "1":
                        attended_lessons += 1
                    elif was == "0":
                        missed_lessons += 1


total_lessons = attended_lessons + missed_lessons


if total_lessons > 0:
    attendance_percent = (attended_lessons / total_lessons) * 100
else:
    attendance_percent = 0

# Вывод
# print(f"Общее количество занятий: {total_lessons}")
# print(f"Посещено: {attended_lessons}")
# print(f"Пропущено: {missed_lessons}")
#print(f"Процент посещаемости: {attendance_percent:.2f}%")

