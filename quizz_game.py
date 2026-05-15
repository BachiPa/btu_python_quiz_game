import random
import math

# ოთახები და ნივთები
forest_nivtebi = ["sword", "coin"]
cave_nivtebi = ["key", "potion"]
river_nivtebi = ["map"]
tower_nivtebi = ["coin", "potion"]
treasure_room_nivtebi = []

# ქულები
key_qulebi = 10
map_qulebi = 8
sword_qulebi = 7
coin_qulebi = 5
potion_qulebi = 6

# სტატუსი
mimdinare_otaxi = "forest"
inventoris_sigrdze = []
chemi_qulebi = 0
chemi_energia = 100
moqmedeba = 0

print("თამაში დაიწყო!!!")
print("")

while True:

    if chemi_energia <= 0:
        print("შენ არ გაქვს საკმარისი ენერგია, თამაში წააგე !!")
        break

    moq_input = input("რისი გაკეთება გინდა? ")
    moq_input = moq_input.lower()

    if moq_input == "quit":
        print("მახვამდის, შემდეგ შეხვედრამდე !!!")
        break

    elif moq_input == "inventory":
        if len(inventoris_sigrdze) == 0:
            print("შენი ინვენტორი ცარიელია")
        else:
            print("შენ გაქვს შემდეგი ნივთები:")
            print(inventoris_sigrdze)

    elif moq_input == "status":
        print("შენ ხარ:", mimdinare_otaxi)
        print("შენი ქულაა:", chemi_qulebi)
        print("შენი ენერგიაა:", chemi_energia)

    elif moq_input == "move":

        # აქ გადაადგილება განვსაზღვრე
        if mimdinare_otaxi == "forest":
            print("შენ შეგიძლია წახვიდე შემდეგ ადგილებშ: cave, river, tower")
        elif mimdinare_otaxi == "cave":
            print("შენ შეგიძლია წახვიდე შემდეგ ადგილებშ: forest, river")
        elif mimdinare_otaxi == "river":
            print("შენ შეგიძლია წახვიდე შემდეგ ადგილებშ: forest, cave, tower")
        elif mimdinare_otaxi == "tower":
            print("შენ შეგიძლია წახვიდე შემდეგ ადგილებშ: forest, river, treasure_room")
        elif mimdinare_otaxi == "treasure_room":
            print("შენ უკვე იმყოფები treasure_room-ში !")

        gadasvla = input("შად გინდა ახლა წასვლა? ")
        gadasvla = gadasvla.lower()

        sheg_gadasvla = False
        if mimdinare_otaxi == "forest":
            if gadasvla == "cave" or gadasvla == "river" or gadasvla == "tower":
                sheg_gadasvla = True
        elif mimdinare_otaxi == "cave":
            if gadasvla == "forest" or gadasvla == "river":
                sheg_gadasvla = True
        elif mimdinare_otaxi == "river":
            if gadasvla == "forest" or gadasvla == "cave" or gadasvla == "tower":
                sheg_gadasvla = True
        elif mimdinare_otaxi == "tower":
            if gadasvla == "forest" or gadasvla == "river" or gadasvla == "treasure_room":
                sheg_gadasvla = True

        if sheg_gadasvla == False:
            print("მანდ წასვლა შეუძლებელია ამ მომენტისთვის!")

        elif gadasvla == "treasure_room":
            if "key" not in inventoris_sigrdze:
                print("შენ არ ფლობ გასაღებს!")
            elif "map" not in inventoris_sigrdze:
                print("შენ არ ფლობ რუკას!")
            elif chemi_qulebi < 20:
                print("შენ არ გაქვს საკმარისი ქულები, გჭირდება 20")
            else:
                mimdinare_otaxi = "treasure_room"
                print("შენ მოხვდი განძის ოთახში!!")

        else:
            energy_lost = random.randint(5, 15)
            chemi_energia = chemi_energia - energy_lost
            mimdinare_otaxi = gadasvla
            moqmedeba = moqmedeba + 1
            print("შენ გადახვედი", mimdinare_otaxi)
            print("დაკარგე", energy_lost, "energy")
            print("დარჩენილი ენერგია:", chemi_energia)

            if moqmedeba == 3 or moqmedeba == 6 or moqmedeba == 9 or moqmedeba == 12 or moqmedeba == 15:
                bonus = math.ceil(chemi_qulebi / 10)
                chemi_energia = chemi_energia + bonus
                print("შენ დაგემატა", bonus, "energy back")

            if mimdinare_otaxi == "forest":
                if len(forest_nivtebi) == 0:
                    print("ცარიელია")
                else:
                    print("შენ ხედავ:", forest_nivtebi)
            elif mimdinare_otaxi == "cave":
                if len(cave_nivtebi) == 0:
                    print("ცარიელია")
                else:
                    print("შენ ხედავ:", cave_nivtebi)
            elif mimdinare_otaxi == "river":
                if len(river_nivtebi) == 0:
                    print("ცარიელია")
                else:
                    print("შენ ხედავ:", river_nivtebi)
            elif mimdinare_otaxi == "tower":
                if len(tower_nivtebi) == 0:
                    print("ცარიელია")
                else:
                    print("შენ ხედავ:", tower_nivtebi)

    elif moq_input == "take":

        if mimdinare_otaxi == "forest":
            if len(forest_nivtebi) == 0:
                print("არაფრის აღება არ შეგიძლია")
            else:
                print("ნივთები ამ ოთახშა:", forest_nivtebi)
                item = input("რომელი ნივთი გინდა? ")
                item = item.lower()
                if item in forest_nivtebi:
                    forest_nivtebi.remove(item)
                    inventoris_sigrdze.append(item)
                    if item == "key":
                        chemi_qulebi = chemi_qulebi + key_qulebi
                        print("შენ აიღე გასაღები! +10 ქულა შენ")
                    elif item == "map":
                        chemi_qulebi = chemi_qulebi + map_qulebi
                        print("შენ აიღე რუკა! +8 ქულა შენ")
                    elif item == "sword":
                        chemi_qulebi = chemi_qulebi + sword_qulebi
                        print("შენ აიღე ხმალი! +7 ქულა შენ")
                    elif item == "coin":
                        chemi_qulebi = chemi_qulebi + coin_qulebi
                        print("შენ აიღე მონეტა! +5 ქულა შენ")
                    elif item == "potion":
                        chemi_qulebi = chemi_qulebi + potion_qulebi
                        print("შენ აიღე წამალი! +6 ქულა შენ")
                    print("ქულების რაოდენობა:", chemi_qulebi)
                else:
                    print("ეგ ნივთი აქ არ არის")

        elif mimdinare_otaxi == "cave":
            if len(cave_nivtebi) == 0:
                print("არაფრის აღება არ შეგიძლია")
            else:
                print("ნივთები ამ ოთახში:", cave_nivtebi)
                item = input("რომელი ნივთი გინდა? ")
                item = item.lower()
                if item in cave_nivtebi:
                    cave_nivtebi.remove(item)
                    inventoris_sigrdze.append(item)
                    if item == "key":
                        chemi_qulebi = chemi_qulebi + key_qulebi
                        print("შენ აიღე გასაღები! +10 ქულა შენ")
                    elif item == "map":
                        chemi_qulebi = chemi_qulebi + map_qulebi
                        print("შენ აიღე რუკა! +8 ქულა შენ")
                    elif item == "sword":
                        chemi_qulebi = chemi_qulebi + sword_qulebi
                        print("შენ აიღე ხმალი! +7 ქულა შენ")
                    elif item == "coin":
                        chemi_qulebi = chemi_qulebi + coin_qulebi
                        print("შენ აიღე მონეტა! +5 ქულა შენ")
                    elif item == "potion":
                        chemi_qulebi = chemi_qulebi + potion_qulebi
                        print("შენ აიღე წამალი! +6 ქულა შენ")
                    print("ქულების რაოდენობა:", chemi_qulebi)
                else:
                    print("ეგ ნივთი აქ არ არის")

        elif mimdinare_otaxi == "river":
            if len(river_nivtebi) == 0:
                print("არაფრის აღება არ შეგიძლია")
            else:
                print("ნივთები ამ ოთახში:", river_nivtebi)
                item = input("რომელი ნივთი გინდა? ")
                item = item.lower()
                if item in river_nivtebi:
                    river_nivtebi.remove(item)
                    inventoris_sigrdze.append(item)
                    if item == "key":
                        chemi_qulebi = chemi_qulebi + key_qulebi
                        print("შენ აიღე გასაღები! +10 ქულა შენ")
                    elif item == "map":
                        chemi_qulebi = chemi_qulebi + map_qulebi
                        print("შენ აიღე რუკა! +8 ქულა შენ")
                    elif item == "sword":
                        chemi_qulebi = chemi_qulebi + sword_qulebi
                        print("შენ აიღე ხმალი! +7 ქულა შენ")
                    elif item == "coin":
                        chemi_qulebi = chemi_qulebi + coin_qulebi
                        print("შენ აიღე მონეტა! +5 ქულა შენ")
                    elif item == "potion":
                        chemi_qulebi = chemi_qulebi + potion_qulebi
                        print("შენ აიღე წამალი! +6 ქულა შენ")
                    print("ქულების რაოდენობა:", chemi_qulebi)
                else:
                    print("ეგ ნივთი აქ არ არის")

        elif mimdinare_otaxi == "tower":
            if len(tower_nivtebi) == 0:
                print("არაფრის აღება არ შეგიძლია")
            else:
                print("ნივთები ამ ოთახში:", tower_nivtebi)
                item = input("რომელი ნივთი გინდა? ")
                item = item.lower()
                if item in tower_nivtebi:
                    tower_nivtebi.remove(item)
                    inventoris_sigrdze.append(item)
                    if item == "key":
                        chemi_qulebi = chemi_qulebi + key_qulebi
                        print("შენ აიღე გასაღები! +10 ქულა შენ")
                    elif item == "map":
                        chemi_qulebi = chemi_qulebi + map_qulebi
                        print("შენ აიღე რუკა! +8 ქულა შენ")
                    elif item == "sword":
                        chemi_qulebi = chemi_qulebi + sword_qulebi
                        print("შენ აიღე ხმალი! +7 ქულა შენ")
                    elif item == "coin":
                        chemi_qulebi = chemi_qulebi + coin_qulebi
                        print("შენ აიღე მონეტა! +5 ქულა შენ")
                    elif item == "potion":
                        chemi_qulebi = chemi_qulebi + potion_qulebi
                        print("შენ აიღე წამალი! +6 ქულა შენ")
                    print("ქულების რაოდენობა:", chemi_qulebi)
                else:
                    print("ეგ ნივთი აქ არ არის")

        elif mimdinare_otaxi == "treasure_room":
            print("არაფრის აღება არ შეგიძლია")

    else:
        print("ეგ მოთხოვნა არ ვიცი, სხვა რამე დაწერე")
        print("მაგალითად: move, take, inventory, status, quit")

    if mimdinare_otaxi == "treasure_room":
        if "key" in inventoris_sigrdze and "map" in inventoris_sigrdze and chemi_qulebi >= 20 and len(inventoris_sigrdze) >= 3:
            print("")
            print("გილოცავ!!!!!!")
            print("შენ იპოვნე საგანძური და გაიმარჯვე!!")
            break

# ბოლოს მივხვდი რომ ქართული შრიფტი არ უნდა გამომეყენებინა იმიმტორო ზოგი ასო ცუდად ჩანდა ტერმინალში მარა ძაან დამეზარა გადათარგმნა და შეცვლა ყველაფრის, იმედია გაიგებთ XDD
# არადა თავიდან ინგლისური შრიფტით მეწერა ქართულად და შევცვალე 