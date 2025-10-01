import requests

marks_url = "https://mapi.itstep.org/v1/mystat/aqtobe/statistic/progress?period=year"
headers = {
    "Authorization": "Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJodHRwczpcL1wvYXV0aC5pdHN0ZXAub3JnXC9hcGlcL2F1dGhcL2xvZ2luIiwiaWF0IjoxNzU5MzI1Nzc2LCJleHAiOjE3NTk5MzA1NzYsIm5iZiI6MTc1OTMyNTc3NiwianRpIjoiWGNnN3Z1VG0zQ3FjZTN4RSIsInN1YiI6MTc1OSwiaWQiOjE3NTksImlkX3VzZXJfc3RvcmFnZSI6ODYzMDcyMCwiZW1haWwiOiJlLm4uYWl6aGFyaWtvdkBtYWlsLnJ1IiwidXNlcm5hbWUiOiJhanpoYV9lbjkxIiwibmFtZSI6Ilx1MDQxNVx1MDQzYlx1MDQzNFx1MDQzZVx1MDQ0MSBcdTA0MTBcdTA0MzlcdTA0MzZcdTA0MzBcdTA0NDBcdTA0NGJcdTA0M2FcdTA0M2VcdTA0MzIiLCJicmFuY2hfaWQiOjM5OCwicHJvamVjdF9pZCI6NTAsImxhbmciOiIiLCJwcm9maWxlIjoic3R1ZGVudCIsIm1vZHVsZSI6Im15c3RhdCIsImJyYW5jaF9hbGlhcyI6ImFxdG9iZSJ9.58EIAsvqART1-qx48-sqPQrqDAu4z9R1622W6YpGscI",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
}

response = requests.get(marks_url, headers=headers)

if response.status_code == 200:
    data = response.json()

    
    #print("Тип data:", type(data))

    #print(data)
    for subject in data: 
        total_averag = data.get("total_average_point", 0)
        #print("Общий средний балл:", total_averag)

else:
    print("Ошибка:", response.status_code, response.text)
