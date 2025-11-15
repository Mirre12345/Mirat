uppgifter = []
val = ""

while val != "4":
    print("\nTO DO LIST")
    print("1. Visa uppgifter")
    print("2. Lägg till uppgift")
    print("3. Ta bort uppgift")
    print("4. Avsluta program")

    val = input("\nVälj ett av alternativen: ")

    if val == "1":
        if len(uppgifter) == 0:
            print("\nDu har inga uppfiter än.")
        else:
            print("\nDina uppgifter")
            for i in range(len(uppgifter)):
                print(str(i + 1) + ". " + uppgifter[i])

    elif val == "2":
        ny = input("\nSkriv en ny uppgift: ")
        uppgifter.append(ny)
        print("\nUppgift tillagd!")
    
    elif val == "3":
        if len(uppgifter) == 0:
            print("Det finnns inga uppgifter att ta bort")
        else:
            print("\nDina uppgifter:")
            for i in range(len(uppgifter)):
                 print(str(i + 1) + ". " + uppgifter[i])

            nummer = int(input("\nVilken uppgift vill du ta bort (nummer)?"))
            uppgifter.pop(nummer - 1)
            print("\nUppgift borttagen!")

    elif val == "4":
        print("Hejdå")
    
    else:
        print("Ogiltigt, försök igen!")
