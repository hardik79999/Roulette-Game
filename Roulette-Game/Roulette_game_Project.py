from tkinter import *
import random

# Initialize Screen
screen = Tk()
screen.geometry("1100x650")
screen.configure(background="#09651a")
screen.title("Roulette Game")

# ----- VARIABLES -----
try:
    start_money = 5000 
except:
    start_money = 5000

total_balance = IntVar(value=start_money)
exp_var = IntVar(value=0) 
minimum_bet = 100
user_choice = [] 

# Naya: Buttons aur Bets ko track karne ke liye dictionaries
buttons_dict = {}     # Button widgets ko store karega
bets_on_items = {}    # Har item par kitna bet laga hai, wo store karega

# ----- LABELS -----

balance_text = StringVar()
balance_text.set(f"BALANCE: {total_balance.get()}\nEXP: 0")

balance_label = Label(screen, textvariable=balance_text, 
                      bg="#FFFDFD", width=25, height=3, font=('arial', 11, 'bold'), fg="black")
balance_label.place(x=800, y=10)

exp_label = Label(screen, text="", fg="green", bg="#FFFDFD", font=('arial', 11, 'bold'))
exp_label.place(x=990, y=10)

warning_label = Label(screen, text="", bg="#09651a", fg="yellow", font=('arial', 12, 'bold'))
warning_label.place(x=800, y=80) 

Label(screen, text="Transactions", font=('arial', 12, 'bold'), bg="#09651a", fg="white").place(x=1000, y=350)
trans_box = Listbox(screen, width=30, height=10, font=('arial', 10))
trans_box.place(x=1000, y=380)

total_profit_label = Label(screen, text="TOTAL: 0", font=('arial', 12, 'bold'), bg="#09651a", fg="white")
total_profit_label.place(x=1000, y=550)

# ----- DEFINITIONS -----
RED_NUMBERS = [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]
ROW_3_NUMS = [3,6,9,12,15,18,21,24,27,30,33,36]
ROW_2_NUMS = [2,5,8,11,14,17,20,23,26,29,32,35]
ROW_1_NUMS = [1,4,7,10,13,16,19,22,25,28,31,34]

# ----- FUNCTIONS -----

def update_ui():
    balance_text.set(f"BALANCE: {total_balance.get()}\nEXP: {exp_var.get()}")

def click(selection):
    current_bal = total_balance.get()
    
    if current_bal < minimum_bet:
        warning_label.config(text="LOW BALANCE", fg="yellow")
        return 

    # Add selection
    user_choice.append(selection)
    
    # Update Bet amount for this specific item
    current_item_bet = bets_on_items.get(selection, 0) + minimum_bet
    bets_on_items[selection] = current_item_bet

    # Deduct money
    total_balance.set(current_bal - minimum_bet)
    exp_var.set(exp_var.get() + minimum_bet)
    
    update_ui()
    
    # --- UI UPDATE ON BUTTON (Yellow Text with Amount) ---
    if selection in buttons_dict:
        btn = buttons_dict[selection]
        # Text ko update karke amount dikhana (Rs. 100 etc)
        # "\n" se amount button ke text ke neeche aayega
        btn.config(text=f"{selection}\n{current_item_bet}", fg="yellow")

def bet():
    if len(user_choice) == 0:
        warning_label.config(text="Please select numbers first!", fg="orange")
        return

    warning_label.config(text="")

    current_bet_amount = exp_var.get()
    trans_box.insert(END, f"Bet: -{current_bet_amount}")
    trans_box.yview(END)
    
    # 2. Spin Logic
    result = random.randint(1, 36)

    if result in RED_NUMBERS:
        result_color = "RED"
    else:
        result_color = "BLACK"

    result_oe = "ODD" if result % 2 != 0 else "EVEN"

    # 3. Winning Check
    round_winnings = 0
    
    for item in user_choice:
        if isinstance(item, int) and item == result:
            round_winnings += minimum_bet * 36
        elif item == result_color:
            round_winnings += minimum_bet * 1.98
        elif item == result_oe:
            round_winnings += minimum_bet * 1.98
        elif item == "1ST 12" and (1 <= result <= 12):
            round_winnings += minimum_bet * 2.93
        elif item == "2ND 12" and (13 <= result <= 24):
            round_winnings += minimum_bet * 2.93
        elif item == "3RD 12" and (25 <= result <= 36):
            round_winnings += minimum_bet * 2.93
        elif item == "1-18" and (1 <= result <= 18):
            round_winnings += minimum_bet * 1.98
        elif item == "19-36" and (19 <= result <= 36):
            round_winnings += minimum_bet * 1.98
        elif item == "ROW 3" and (result in ROW_3_NUMS):
            round_winnings += minimum_bet * 2.93
        elif item == "ROW 2" and (result in ROW_2_NUMS):
            round_winnings += minimum_bet * 2.93
        elif item == "ROW 1" and (result in ROW_1_NUMS):
            round_winnings += minimum_bet * 2.93

    if round_winnings > 0:
        total_balance.set(total_balance.get() + round_winnings)
        trans_box.insert(END, f"Won: +{round_winnings}")
        trans_box.yview(END)

    net_profit = round_winnings - current_bet_amount
    
    if net_profit >= 0:
        exp_label.config(text=f"+{net_profit}", fg="green")
    else:
        exp_label.config(text=f"{net_profit}", fg="red")
        
    screen.after(3000, lambda: exp_label.config(text=""))

    grand_total = total_balance.get() - start_money
    total_profit_label.config(text=f"TOTAL P/L: {grand_total}")
    
    # 6. RESET LOGIC
    
    # Buttons ko wapas normal (White) karna
    for selection, btn in buttons_dict.items():
        btn.config(text=f"{selection}", fg="white")
    
    bets_on_items.clear() # Bets clear karna
    exp_var.set(0)
    user_choice.clear()
    update_ui()

    res_btn.config(text=f"{result}\n{result_color}\n{result_oe}")

# ----- BUTTONS -----

def create_buttons():
    # ROW 1 (3, 6, 9...)
    x = 10
    y = 100
    for i in range(3, 37, 3):
        btn_color = "#f90505"
        if i in [6, 15, 24, 33]:
            btn_color = "#000000"
        
        # Button banaya aur variable 'btn' mein store kiya
        btn = Button(screen, text=i, width=6, height=2, font=('arial', 11, 'bold'), fg="white", 
                     bg=btn_color, command=lambda n=i: click(n))
        btn.place(x=x, y=y)
        
        # Dictionary mein save kiya
        buttons_dict[i] = btn
        x += 80

    # ROW 2 (2, 5, 8...)
    x = 10
    y = 180
    for i in range(2, 36, 3):
        btn_color = "#f90505"
        if i in [2, 8, 11, 17, 20, 26, 29, 35]:
            btn_color = "#000000"
        
        btn = Button(screen, text=i, width=6, height=2, font=('arial', 11, 'bold'), fg="white", 
                     bg=btn_color, command=lambda n=i: click(n))
        btn.place(x=x, y=y)
        buttons_dict[i] = btn
        x += 80

    # ROW 3 (1, 4, 7...)
    x = 10
    y = 260
    for i in range(1, 35, 3):
        btn_color = "#f90505"
        if i in [4, 10, 13, 22, 28, 31]:
            btn_color = "#000000"
        
        btn = Button(screen, text=i, width=6, height=2, font=('arial', 11, 'bold'), fg="white", 
                     bg=btn_color, command=lambda n=i: click(n))
        btn.place(x=x, y=y)
        buttons_dict[i] = btn
        x += 80

create_buttons()

# SIDE & BOTTOM BUTTONS helper function
def create_custom_btn(text, x, y, w, h, bg, cmd_val):
    b = Button(screen, text=text, bg=bg, width=w, height=h, font=('arial', 11, 'bold'), 
               fg="white", command=lambda: click(cmd_val))
    b.place(x=x, y=y)
    buttons_dict[cmd_val] = b # Save to dict

# Creating other buttons using the helper to save lines and store them easily
create_custom_btn("2/1", 1000, 100, 7, 2, "#144C03", "ROW 3")
create_custom_btn("2/1", 1000, 180, 7, 2, "#144C03", "ROW 2")
create_custom_btn("2/1", 1000, 260, 7, 2, "#144C03", "ROW 1")

create_custom_btn("1ST 12", 10, 320, 33, 3, "#144C03", "1ST 12")
create_custom_btn("2ND 12", 330, 320, 33, 3, "#144C03", "2ND 12")
create_custom_btn("3RD 12", 650, 320, 33, 3, "#144C03", "3RD 12")

create_custom_btn("ODD", 10, 400, 15, 3, "#144C03", "ODD")
create_custom_btn("EVEN", 173, 400, 15, 3, "#144C03", "EVEN")

create_custom_btn("RED", 330, 400, 15, 3, "#FF0000", "RED")
create_custom_btn("BLACK", 490, 400, 15, 3, "#000000", "BLACK")

create_custom_btn("1-18", 650, 400, 15, 3, "#144C03", "1-18")
create_custom_btn("19-36", 814, 400, 15, 3, "#144C03", "19-36")

# Result Button
res_btn = Button(screen, text="RESULT", bg="#823804", width=25, height=5, font=('arial', 11, 'bold'), fg="white")
res_btn.place(x=700, y=500)

# Main Bet Button
Button(screen, text="BET / SPIN", bg="#823804", width=25, height=5, font=('arial', 11, 'bold'), fg="white", command=bet).place(x=365, y=500)

screen.mainloop()