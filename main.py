bit=1000
terabait=bit/8/ 1000000000000000
giga_bait=bit/8000000000
kilo_bait = bit/8000
bait=bit/8
print(f"вот столько 1000 бит в терабайт:{terabait}")
print(f"вот столько 1000 бит в гигабайт:{giga_bait}")
print(f"вот столько 1000 бит в килобайт:{kilo_bait}")
print(f"вот столько 1000 бит в байт:{bait}")


def stroka(line,symbols):
    chars_strok = line*symbols
    total_symbols = chars_strok * 2
    print(f"вот столько {total_symbols}")
    return total_symbols

stroka(60,1000)


weather = input("введите время года ")
pogoda= input("введите погоду ")
if weather == "зима":
    if pogoda == "снег":
        print("наденьте пуховик или куртку")
    elif pogoda == "холодно":
        print("наденьте пуховик шапку и перчатки")
    else:
        print("наденьте ту одежду чтобы небыло не холодно не жарко")
elif weather=="весна":
    if pogoda == "прохладно":
        print("оденьте куртку")
    elif pogoda == "тепло":
        print("наденьте ветровку")
    else:
        print("наденьте ту одежду чтобы небыло не холодно не жарко")
elif weather == "лето":
    if pogoda == "жарко":
        print("наденьте майку и шорты")
    elif pogoda == "тепло":
        print("наденьте кофту")
    else:
        print("наденьте ту одежду чтобы небыло не холодно не жарко")
elif weather == "осень":
    if pogoda == "дождливо":
        print("оденьте куртку и сапоги")
    elif pogoda == "холодно":
        print("наденьте куртку и ветровку")
    else:
        print("наденьте ту одежду чтобы небыло не холодно не жарко")
else:
    print("я не знаю что вам надеть")



