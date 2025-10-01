import requests

def отправить_домашку(homework_id, file_token,  comment="Домашка от PyQt"):
    url = f"https://mapi.itstep.org/v1/mystat/aqtobe/homework/create/{homework_id}/communication/"
    
    headers = {
        "Authorization": f"Bearer:eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJodHRwczpcL1wvYXV0aC5pdHN0ZXAub3JnXC9hcGlcL2F1dGhcL2xvZ2luIiwiaWF0IjoxNzU5MzI1Nzc2LCJleHAiOjE3NTk5MzA1NzYsIm5iZiI6MTc1OTMyNTc3NiwianRpIjoiWGNnN3Z1VG0zQ3FjZTN4RSIsInN1YiI6MTc1OSwiaWQiOjE3NTksImlkX3VzZXJfc3RvcmFnZSI6ODYzMDcyMCwiZW1haWwiOiJlLm4uYWl6aGFyaWtvdkBtYWlsLnJ1IiwidXNlcm5hbWUiOiJhanpoYV9lbjkxIiwibmFtZSI6Ilx1MDQxNVx1MDQzYlx1MDQzNFx1MDQzZVx1MDQ0MSBcdTA0MTBcdTA0MzlcdTA0MzZcdTA0MzBcdTA0NDBcdTA0NGJcdTA0M2FcdTA0M2VcdTA0MzIiLCJicmFuY2hfaWQiOjM5OCwicHJvamVjdF9pZCI6NTAsImxhbmciOiIiLCJwcm9maWxlIjoic3R1ZGVudCIsIm1vZHVsZSI6Im15c3RhdCIsImJyYW5jaF9hbGlhcyI6ImFxdG9iZSJ9.58EIAsvqART1-qx48-sqPQrqDAu4z9R1622W6YpGscI",
        "Content-Type": "application/json"
    }
    
    data = {
        "type_name": "homework_student_comment",
        "comment": comment,
        "file": file_token  
    }
    
    response = requests.post(url, headers=headers, json=data)
    
    print("Код ответа:", response.status_code)
    print("Ответ:", response.text)
    
    if response.status_code == 200:
        print("Домашка отправлена успешно!")
    else:
        print("Ошибка при отправке:", response.status_code)

# Пример вызова
file_token = "np7b4GocwFuQ78iMdtAWEdTNfhUv3YsR"
homework_id = 47406

отправить_домашку(homework_id, file_token)
