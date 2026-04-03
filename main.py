#1-misol
sozlar = ["python", "code", "java", "script", "html", "database"]
print(sozlar)
natija = list(filter(lambda s: len(s) > 4 and "e" not in s, sozlar))
print(natija)

#2-misol
roy = [5, 12, 7, 24, 9, 16, 3, 18, 11]
print(roy)
sonlar = list(filter(lambda el: el > 10 and el % 2 == 0, roy))
print(sonlar)

#3-misol
roy = ["site.com", "test.org", "blog.uz", "info.org", "web.net"]
result = [site for site in roy if site.endswith(".org")]
print(result)

#4-misol
roy = [12, 8, 24, 15, 36, 9, 48, 20, 72]
print(roy)
sonlar = list(filter(lambda el: el % 4 == 0 and el % 6 == 0, roy))
print(sonlar)

#5-misol
roy = ["salom", "dunyo", "kitob", "oquvchi", "uy", "maktab"]
print(roy)
sozlar = list(filter(lambda el: len(el) % 2 != 0, roy))
print(sozlar)
