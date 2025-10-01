import requests
from datetime import datetime

def get_homeworks():
    marks_url = "https://mapi.itstep.org/v1/mystat/aqtobe/homework/list?status=3&limit=1000&sort=-hw.time"
    headers = {
        "Authorization": "Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJodHRwczpcL1wvYXV0aC5pdHN0ZXAub3JnXC9hcGlcL2F1dGhcL2xvZ2luIiwiaWF0IjoxNzU5MzI1Nzc2LCJleHAiOjE3NTk5MzA1NzYsIm5iZiI6MTc1OTMyNTc3NiwianRpIjoiWGNnN3Z1VG0zQ3FjZTN4RSIsInN1YiI6MTc1OSwiaWQiOjE3NTksImlkX3VzZXJfc3RvcmFnZSI6ODYzMDcyMCwiZW1haWwiOiJlLm4uYWl6aGFyaWtvdkBtYWlsLnJ1IiwidXNlcm5hbWUiOiJhanpoYV9lbjkxIiwibmFtZSI6Ilx1MDQxNVx1MDQzYlx1MDQzNFx1MDQzZVx1MDQ0MSBcdTA0MTBcdTA0MzlcdTA0MzZcdTA0MzBcdTA0NDBcdTA0NGJcdTA0M2FcdTA0M2VcdTA0MzIiLCJicmFuY2hfaWQiOjM5OCwicHJvamVjdF9pZCI6NTAsImxhbmciOiIiLCJwcm9maWxlIjoic3R1ZGVudCIsIm1vZHVsZSI6Im15c3RhdCIsImJyYW5jaF9hbGlhcyI6ImFxdG9iZSJ9.58EIAsvqART1-qx48-sqPQrqDAu4z9R1622W6YpGscI"  
    }

    response = requests.get(marks_url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        lessons = data.get("data", [])

        if not lessons:
            return []

        
        for lesson in lessons:
            try:
                lesson_date = datetime.strptime(lesson.get("creation_time", ""), "%Y-%m-%d")
            except ValueError:
                lesson_date = datetime.min
            lesson["sort_key"] = lesson_date

            
            if "homework_stud" not in lesson or lesson["homework_stud"] is None:
                lesson["homework_stud"] = {"file_path": None}

        sorted_lessons = sorted(lessons, key=lambda x: x["sort_key"], reverse=True)
        return sorted_lessons

    else:
        print("Ошибка при запросе:", response.status_code, response.text)
        return []
if __name__ == "__main__":
    homeworks = get_homeworks()
    if not homeworks:
        print("❌ Ничего не пришло — список пуст.")
    else:
        print("✅ Пришли домашки:")
        for hw in homeworks:
            print(hw["name_spec"], hw["creation_time"])


