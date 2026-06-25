import random
import faker

fake = faker.Faker('pl_PL')

LICZBA_NAUCZYCIELI = 250
LICZBA_SAL = 250
ROZMIAR_PLIKU = 8000
LICZBA_DNI = 5
LICZBA_GODZIN = 15

print(LICZBA_NAUCZYCIELI * LICZBA_GODZIN * LICZBA_DNI)
print(LICZBA_SAL * LICZBA_GODZIN * LICZBA_DNI)

def generate_teachers(n):
    teachers = set()
    while len(teachers) < n:
        if random.random() < 0.5:
            name = f"{fake.first_name_male()} {fake.last_name_male()}"
        else:
            name = f"{fake.first_name_female()} {fake.last_name_female()}"
        teachers.add(name)
    return list(teachers)

def generate_classrooms(n):
    classrooms = set()
    while len(classrooms) < n:
        room = f"{random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J'])}{random.randint(100, 750)}"
        classrooms.add(room)
    return list(classrooms)

nauczycielt = generate_teachers(LICZBA_NAUCZYCIELI)
salat = generate_classrooms(LICZBA_SAL)

przedmiott = [
    "Matematyka", "Fizyka", "Informatyka", "Mechanika",
    "Elektrotechnika", "Chemia", "Automatyka", "Robotyka",
    "Elektronika", "Budownictwo", "Materiałoznawstwo", "Analiza danych",
    "Grafika komputerowa", "Bazy danych", "Sieci komputerowe", "Programowanie",
    "Algorytmy", "Systemy operacyjne", "Sztuczna inteligencja", "Projektowanie CAD",
]

kierunkit = [
    "Informatyka", "Automatyka i Robotyka", "Elektronika", "Energetyka",
    "Budownictwo", "Mechanika i Budowa Maszyn", "Transport", "Chemia Stosowana",
    "Matematyka Stosowana", "Fizyka Techniczna", "Telekomunikacja", "Architektura",
    "Gospodarka Przestrzenna", "Zarządzanie", "Logistyka", "Mechatronika",
    "Inżynieria Materiałowa", "Biotechnologia", "Nanotechnologia", "Ochrona Środowiska",
]

semestrt = ["I", "II", "III", "IV", "V", "VI", "VII"]
typt = ["[W]", "[C]", "[P]", "[L]"]

def create_cube(x, y, z, fill=None):
    return [[[fill for _ in range(z)] for _ in range(y)] for _ in range(x)]

timeDateSpaceCube = create_cube(LICZBA_DNI, LICZBA_GODZIN, LICZBA_SAL, fill=0)
group_schedule = {}
teacher_schedule = {}

def generateLesson():
    global timeDateSpaceCube, group_schedule, teacher_schedule
    dzien = random.randint(0, 4)
    godzina = random.randint(7, 20)
    czas_trwania = random.randint(1, 3)
    sala_idx = random.randint(0, len(salat) - 1)
    przedmiot_idx = random.randint(0, len(przedmiott) - 1)
    nauczyciel_idx = random.randint(0, len(nauczycielt) - 1)
    semestr_idx = random.randint(0, len(semestrt) - 1)
    kierunek_idx = random.randint(0, len(kierunkit) - 1)
    typ_idx = random.randint(0, len(typt) - 1)
    grupa = random.randint(1, 3)

    group_key = (kierunek_idx, semestr_idx, grupa)
    teacher_key = nauczyciel_idx

    if group_key not in group_schedule:
        group_schedule[group_key] = [[0 for _ in range(LICZBA_GODZIN)] for _ in range(LICZBA_DNI)]
    if teacher_key not in teacher_schedule:
        teacher_schedule[teacher_key] = [[0 for _ in range(LICZBA_GODZIN)] for _ in range(LICZBA_DNI)]
    liczbaProb = 0

    while True:
        liczbaProb = liczbaProb + 1
        kolizja = False
        for t in range(czas_trwania):
            hour_index = godzina - 7 + t
            if hour_index < 0 or hour_index >= LICZBA_GODZIN :
                kolizja = True
                break
            # kolizja sali
            if timeDateSpaceCube[dzien][hour_index][sala_idx] == 1:
                kolizja = True
                break
            # kolizja grupy (kierunek, semestr, grupa)
            if group_schedule[group_key][dzien][hour_index] == 1:
                kolizja = True
                break
            # kolizja nauczyciela
            if teacher_schedule[teacher_key][dzien][hour_index] == 1:
                kolizja = True
                break
        if not kolizja:
            for t in range(czas_trwania):
                hour_index = godzina - 7 + t
                timeDateSpaceCube[dzien][hour_index][sala_idx] = 1
                group_schedule[group_key][dzien][hour_index] = 1
                teacher_schedule[teacher_key][dzien][hour_index] = 1
            break
        else:
            # spróbuj zmienić termin i nauczyciela aby znaleźć alternatywę
            dzien = random.randint(0, 4)
            godzina = random.randint(7, 18)
            sala_idx = random.randint(0, len(salat) - 1)
            nauczyciel_idx = random.randint(0, len(nauczycielt) - 1)
            if liczbaProb > 30:
                czas_trwania = 1
            teacher_key = nauczyciel_idx
            if teacher_key not in teacher_schedule:
                teacher_schedule[teacher_key] = [[0 for _ in range(LICZBA_GODZIN)] for _ in range(LICZBA_DNI)]

    linia = (
        f"{dzien};{godzina};{czas_trwania};{nauczycielt[nauczyciel_idx]};"
        f"{salat[sala_idx]};{przedmiott[przedmiot_idx]};{typt[typ_idx]};"
        f"{semestrt[semestr_idx]};{kierunkit[kierunek_idx]};{grupa}"
    )

    return linia

fileName = "lessonsNoCollisonsTest.txt"
with open(fileName, "w", encoding="utf-8") as f:
    for i in range(ROZMIAR_PLIKU):
        lessonLine = generateLesson()
        f.write(lessonLine + "\n")