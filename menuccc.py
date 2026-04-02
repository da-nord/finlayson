def main():
    print("DESTINATIONS")
    print("a--- airport")
    print("h--- hospital")
    print("l--- library")
    print("m--- mall")
    print("s--- stadium")
    print("t--- techpark")
    print("u--- university")
    choice=input("make choice ")
    if choice=="a":
        airport()
    elif choice=="h":
        hospital()
    elif choice=="l":
        library()
    elif choice=="m":
        mall()
    elif choice=="s":
        stadium()
    elif choice=="t":
        techpark()
    elif choice=="u":
        university()
    else:
        print("follow menu please")

main()
