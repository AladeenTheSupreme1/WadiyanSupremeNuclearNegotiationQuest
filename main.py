import sys
import time

def print_aladeen(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def start_game():
    print_aladeen("--- WADIYAN SUPREME NUCLEAR NEGOTIATION QUEST ---")
    print_aladeen("Greetings, Supreme Leader! You are at the United Nations.")
    print_aladeen("The Western infidels are questioning the 'pointy-ness' of your missiles.")
    print_aladeen("You must convince them that they are Aladeen, not Aladeen.")
    
    first_choice()

def first_choice():
    print_aladeen("\nThe US Ambassador asks: 'Is it true your nuclear program is for peaceful energy?'")
    print_aladeen("1. 'Yes, it is very peaceful. We use it to power our microwave ovens.'")
    print_aladeen("2. 'Of course it is for energy! The energy required to erase you from the map!'")
    print_aladeen("3. Laugh hysterically for 5 minutes.")
    
    choice = input("> ")
    if choice == "1":
        print_aladeen("The Ambassador looks skeptical. 'Microwave ovens? Really?'")
        print_aladeen("You have been too Aladeen. Try again.")
        first_choice()
    elif choice == "2":
        print_aladeen("The room gasps! Your guards start cheering. This is very Aladeen!")
        second_choice()
    elif choice == "3":
        print_aladeen("The entire UN General Assembly joins in. It is a moment of pure Aladeen harmony.")
        second_choice()
    else:
        print_aladeen("Invalid choice! That is not Aladeen!")
        first_choice()

def second_choice():
    print_aladeen("\nA journalist from the BBC stands up: 'Supreme Leader, why must the missiles be pointy?'")
    print_aladeen("1. 'Because round is not scary. Pointy is scary!'")
    print_aladeen("2. 'It is a Wadiyan tradition since the 14th century.'")
    print_aladeen("3. Order your guards to take him away.")
    
    choice = input("> ")
    if choice == "1":
        print_aladeen("Exactly! You demonstrate the pointy-ness with your fingers. Everyone is terrified.")
        final_choice()
    elif choice == "2":
        print_aladeen("They check Wikipedia and find out Wadiya didn't exist in the 14th century. Embarrassing!")
        second_choice()
    elif choice == "3":
        print_aladeen("The guard takes him to the 'special room'. The room is now much more Aladeen.")
        final_choice()
    else:
        print_aladeen("That choice is Aladeen (negative). Try again.")
        second_choice()

def final_choice():
    print_aladeen("\nFinally, the vote for sanctions begins. What do you do?")
    print_aladeen("1. Threaten to push the 'Big Red Button'.")
    print_aladeen("2. Offer everyone a free 7-star vacation in Wadiya (guaranteed to be Aladeen).")
    print_aladeen("3. Rewrite the ballots so every vote is for Aladeen.")
    
    choice = input("> ")
    if choice == "1":
        print_aladeen("The sanctions are dropped immediately! VICTORY FOR WADIYA!")
        end_game(True)
    elif choice == "2":
        print_aladeen("They accept the vacation, but then they see the 'Special Accommodation'. Sanctions intensified!")
        end_game(False)
    elif choice == "3":
        print_aladeen("Classic Wadiyan Democracy! 112% of the UN voted for you! VICTORY!")
        end_game(True)
    else:
        print_aladeen("You hesitated. That is not how a Supreme Leader acts.")
        final_choice()

def end_game(victory):
    if victory:
        print_aladeen("\nCONGRATULATIONS! You have successfully defended the nuclear program!")
        print_aladeen("The world is now 100% Aladeen!")
    else:
        print_aladeen("\nGAME OVER. You have been deposed. This is very Aladeen (the bad one).")
    
    print_aladeen("\nPress Enter to exit.")
    input()

if __name__ == "__main__":
    start_game()
