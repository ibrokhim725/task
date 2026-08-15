#1 savol
numbers	=	[12,	45,	3,	67,	23,	89,	5]
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)
#2 savol
student	=	("Aziz",	20,	"Toshkent",	"Backend	dasturchi")
#2
#student.add("Samarqand")
#print(student)
#3 savol
#List va Tuple farqlari: 1 list o'zgaruvchan, tuple o'zgarmas.
#2 listning qavsi tortburchak, tupleniki esa oddiy qavs.
#3 listni 11 ta metodi bor, tupleda esa 2 ta.
#4 savol
set_a	=	{1,	2,	3,	4,	5}
set_b	=	{4,	5,	6,	7,	8}
print(set_a.intersection(set_b))
print(set_a.union(set_b))
print(set_a.difference(set_b))
#5 savol
my_set	=	{1,	2,	2,	3,	3,	3,	4}
my_set.add(5)
print(my_set)
#xatolik : 1 setga add qilib list qoshilyapti, setga listni qoshib bo'lmaydi,ham add metodi oddiy qavs bilan ishlaydi.
#2 add metodi bilan faqat bitta element qoshib bo'ladi. 3 yangilangan setni terminalda chiqarish uchun printni oxirida yozish kerak.
# Setning 2 ta asosiy xususiyati: 1 takrorlanmas, 2 tartibsiz.
#6 savol
dicto={"name":"Malika","age":22,"course":"Python","grade":"A"}
dicto["age"]=23
dicto.update({"city":"Samarqand"})
dicto.pop("grade")
print(dicto)
#7 savol
info	=	{"a":	1,	"b":	2,	"c":	3,	"d":	4}
print(info.keys())
print(info.values())
print(info.items())
for robot in info:
    print(robot)
yut = info.get("e")
print(yut)
#8 savol
students	=	{
"student1":	{"name":	"Aziz",	"grade":	90},
"student2":	{"name":	"Vali",	"grade":	85}
}
toy = students.get("student1").get("name")
print(toy)
students["student2"]["grade"]=95
students.update({"student3":	{"name":	"Kamola",	"grade":	
100}})
print(students)
#9 savol
sonu=1
while sonu<20:
    if sonu%2 ==0 :
        print(sonu)
    sonu+=1
#10 savol
sano=1
while sano<50:
    if sano == 26:
        break
    elif sano % 3 == 0:
        sano+=1
        continue
    print(sano)
    sano+=1