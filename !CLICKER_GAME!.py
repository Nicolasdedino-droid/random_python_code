import sys, os

upgrades = {
"Upgrade1": 1_00, #100 
"Upgrade2": 1_000, #1k
"Upgrade3": 75_000, #75k
"Upgrade4": 50_000_0, #5m
"Upgrade5": 15_000_0000, #150m
"Upgrade6": 10_000_000_000, #10b
"Upgrade7": 100_000_000_000, #100b
"FinalUpgrade": 100_000_000_000_000_000_000_000 #-_-
}

user_orientation = '''Upgrade 1: 100 coins.
Upgrade 2: 1k coins
Upgrade 3: 75k coins
Upgrade 4: 5M coins
Upgrade 5: 150M coins
Upgrade 6: 10B coins
Upgrade 7: 100b coins
Final Upgrade: . . .
'''

instruction = '''Hello! This is a clicker game CLI with Python. So, do you want know more things right?
       
Type "b" to buy upgrade.

Type "L" to see these upgrades.

Type "q" to quit and see a lovely message

Type "c" to clear your screen. 

Thats all! ;P'''

class Game:
    def __init__(self, money=0, click=1):
        self.money = money
        self.click = click
        
    def upgrade(self):
        if self.money > upgrades["FinalUpgrade"]:
            print('Congratulations! You bought the final upgrade...Type "##5$" to get admin mode')
            self.money -= upgrades['FinalUpgrade']
            self.click *= self.money
            
        elif self.money > upgrades["Upgrade7"]:
            self.money -= upgrades['Upgrade7']
            self.click *= 100
            
        elif self.money > upgrades["Upgrade6"]:
            self.money -= upgrades['Upgrade6']
            self.click *= 2
        
        elif self.money > upgrades["Upgrade5"]:
            self.money -= upgrades['Upgrade5']
            self.click += 500_000_00 #50M
            
        elif self.money > upgrades["Upgrade4"]:
            self.money -= upgrades['Upgrade4']
            self.click += 10_000 #10k
            
        elif self.money > upgrades["Upgrade3"]:
            self.money -= upgrades['Upgrade3']
            self.click += 500
            
        elif self.money > upgrades["Upgrade2"]:
            self.money -= upgrades['Upgrade2']
            self.click += 15
            
        elif self.money > upgrades["Upgrade1"]:
            self.money -= upgrades['Upgrade1']
            self.click += 1
            
        else:
            print('poor XD')    
        
game = Game()

while True:
    gain = input('>>> ').lower()
    if gain == '':
        game.money += game.click
        print(f"Your money: {game.money}")    
    match gain:
        case 'help': print(instruction)
        
        case 'b': game.upgrade()
        
        case 'l': print(user_orientation)
        
        case 'q': sys.exit('YOU LEAVE BECAUSE YOU HATE MY GAME- Oh...Bye.')
        case 'c': os.system('cls' if os.name == 'nt' else 'clear')
        
        case '##5$':
            print('ADMIN ACTIVE!\nType "click" to set click or type "money" to set money.')
            admin_command = input('<admin>>>: ')
            if admin_command == 'money':
                set_money = int(input('Set money: '))
                game.money = set_money
                
            if admin_command == 'click':
                set_click = int(input('Set click: '))
                game.click = set_click